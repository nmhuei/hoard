#!/usr/bin/env python3
"""
Headless QUIC client for "Minions in 16k" — with the 16-byte UDP-router prefix
shim implemented (task 1) and a play-policy loop wired in (task 3).

================================  THE SHIM  ================================
Reversed byte-exact from client::net::spawn_prefix_shim::{{closure}}::{{closure}}
(0x024a9130 in client_linux; objdump x-disasm in solve/attempt-claude-01/).

OUTBOUND  (client -> matchmaker/router), PROVEN:
  * At shim entry: `movdqu 0x40(%rbx),%xmm0 ; movdqu %xmm0,0x1050(%rbx)`
    copies the 16-byte instance_id (captured in the closure env at +0x40) into
    the send-buffer prefix slot at +0x1050.
  * The original datagram is memcpy'd to +0x1060 (i.e. right after the prefix):
    `lea 0x1060(%r15),%rdi ; lea 0x50(%r15),%rsi ; call memcpy`.
  * Total length sent = payload_len + 0x10:  `lea 0x10(%rdx),%r14`.
  * Sent via `send` (connected socket) / `sendto` (unconnected) with flags
    0x4000 (MSG_NOSIGNAL); both variants use the same prefix+payload buffer and
    the +16 length.  Inline fast-path buffer holds payloads up to 0x800 bytes
    (0x810 incl. prefix); larger payloads take an equivalent heap path.
  => every outbound UDP datagram is exactly:  instance_id[16] || quic_datagram

INBOUND  (router -> client):
  * The shim closure contains EXACTLY ONE memcpy (the prepend above) and NO
    length-shortening / +16 pointer math on any recv buffer.  i.e. it does NOT
    strip a prefix on inbound.  Best reading: the router replies with plain QUIC.
  * To be robust either way we sniff: if an inbound datagram begins with the
    exact 16-byte instance_id we strip it, otherwise we pass it through.  QUIC
    headers never coincidentally equal a random 16-byte id, so this is safe.
    Override with --strip-inbound {auto,always,never}.

TLS / TRANSPORT (from strings + --help, confirmed phase 1):
  * quinn/rustls, ALPN "minions-in-16k".
  * --key  -> per-match access key, carried inside the tag-0 Join payload.
  * --cert-hash / MINIONS_CERTHASH -> SHA-256 over the server DER cert (pin).
  * MINIONS_INSECURE -> skip normal WebPKI verification.
  * --instance-id -> 16-byte hex id, the router-demux prefix above.

>>> There is NO live instance wired up.  Running --remote without a real
>>> matchmaker line will not connect.  See findings.md "NEED LIVE INSTANCE".
"""
from __future__ import annotations

import argparse
import asyncio
import hashlib
import json
import os
import ssl
import sys
import time
from typing import Any, Optional

import protocol_codec as pc

# ALPN recovered byte-exact from client::net::dev_client_config: it mallocs 9
# bytes and writes movabs "minions/" (0x2f736e6f696e696d LE) + 'minions/'+'0'.
# (Phase-1's "minions-in-16k" was the glTF asset *generator* string — wrong.)
ALPN = "minions/0"
INSTANCE_ID_LEN = 16
PREPEND_LEN = INSTANCE_ID_LEN  # proven: 16-byte prefix


# ---------------------------------------------------------------------------
# Transport shim
# ---------------------------------------------------------------------------
class _PrefixSendTransport:
    """Wrap an asyncio DatagramTransport: prepend `prefix` to every sendto().

    This reproduces the proven outbound half of spawn_prefix_shim: one prepend
    of the raw 16-byte instance_id per datagram, payload immediately after.
    """

    def __init__(self, transport: Any, prefix: bytes) -> None:
        self._t = transport
        self._prefix = prefix

    def sendto(self, data: bytes, addr: Any = None) -> None:
        self._t.sendto(self._prefix + data, addr)

    def __getattr__(self, name: str) -> Any:  # delegate close()/get_extra_info()/...
        return getattr(self._t, name)


def _build_protocol_class():
    """Subclass aioquic's QuicConnectionProtocol with the prefix shim.

    Done lazily so the module imports without aioquic (offline self-test path).
    """
    from aioquic.asyncio.protocol import QuicConnectionProtocol

    class PrefixShimProtocol(QuicConnectionProtocol):
        prefix: bytes = b""
        strip_mode: str = "auto"  # auto | always | never
        _dbg_in = 0
        _dbg_out = 0

        def connection_made(self, transport: Any) -> None:
            if self.prefix:
                transport = _PrefixSendTransport(transport, self.prefix)
            super().connection_made(transport)

        def quic_event_received(self, event: Any) -> None:
            # Capture QUIC DATAGRAM frames (the game's high-rate Snapshot channel).
            from aioquic.quic.events import DatagramFrameReceived
            if isinstance(event, DatagramFrameReceived):
                if not hasattr(self, "rx_datagrams"):
                    self.rx_datagrams = []
                self.rx_datagrams.append(event.data)
            super().quic_event_received(event)

        def datagram_received(self, data: bytes, addr: Any) -> None:
            if os.environ.get("MINIONS_DEBUG") and self._dbg_in < 12:
                self._dbg_in += 1
                print(f"[in #{self._dbg_in}] len={len(data)} head={data[:24].hex()}", file=sys.stderr)
            if self.prefix:
                if self.strip_mode == "always":
                    if len(data) < len(self.prefix):
                        return
                    data = data[len(self.prefix):]
                elif self.strip_mode == "auto" and data[:len(self.prefix)] == self.prefix:
                    data = data[len(self.prefix):]
                # "never": pass through unchanged
            super().datagram_received(data, addr)

    if os.environ.get("MINIONS_DEBUG"):
        _orig_sendto = _PrefixSendTransport.sendto
        def _dbg_sendto(self, data, addr=None):
            if not hasattr(self, "_n"):
                self._n = 0
            if self._n < 6:
                self._n += 1
                print(f"[out #{self._n}] +prefix, total={len(self._prefix)+len(data)} "
                      f"head={(self._prefix+data)[:24].hex()}", file=sys.stderr)
            _orig_sendto(self, data, addr)
        _PrefixSendTransport.sendto = _dbg_sendto

    return PrefixShimProtocol


def _hex16(text: Optional[str]) -> Optional[bytes]:
    if not text:
        return None
    raw = bytes.fromhex(text.replace("0x", "").strip())
    if len(raw) != INSTANCE_ID_LEN:
        raise ValueError(f"--instance-id must decode to exactly {INSTANCE_ID_LEN} bytes")
    return raw


def _parse_remote(remote: str) -> tuple[str, int]:
    host, _, port = remote.rpartition(":")
    if not host or not port:
        raise ValueError("remote must look like host:port")
    return host.strip("[]"), int(port, 10)


# ---------------------------------------------------------------------------
# Cert pinning (custom verifier, mirrors MINIONS_CERTHASH / --cert-hash)
# ---------------------------------------------------------------------------
def _peer_cert_der(protocol: Any) -> Optional[bytes]:
    quic = getattr(protocol, "_quic", None)
    tls = getattr(quic, "tls", None) if quic else None
    for base in (tls, quic):
        if base is None:
            continue
        for name in ("_peer_certificate", "peer_certificate", "certificate"):
            val = getattr(base, name, None)
            if val is None:
                continue
            if isinstance(val, bytes):
                return val
            data = getattr(val, "public_bytes", None)
            if callable(data):
                try:
                    from cryptography.hazmat.primitives.serialization import Encoding
                    return val.public_bytes(Encoding.DER)
                except Exception:
                    pass
            raw = getattr(val, "data", None)
            if isinstance(raw, bytes):
                return raw
    return None


# ---------------------------------------------------------------------------
# Live play
# ---------------------------------------------------------------------------
async def _run_live(args: argparse.Namespace) -> int:
    try:
        from aioquic.asyncio import connect
        from aioquic.quic.configuration import QuicConfiguration
    except ModuleNotFoundError:
        print("aioquic not installed; install it (pip install aioquic) to run live. "
              "Offline parts are reachable via --self-test.", file=sys.stderr)
        return 2

    prefix = _hex16(args.instance_id)
    host, port = _parse_remote(args.remote)

    cfg = QuicConfiguration(is_client=True, alpn_protocols=[ALPN])
    if args.insecure or args.cert_hash:
        cfg.verify_mode = ssl.CERT_NONE  # custom pin check happens post-handshake

    ProtoCls = _build_protocol_class()

    def factory(*a: Any, **k: Any):
        p = ProtoCls(*a, **k)
        if prefix:
            p.prefix = prefix
            p.strip_mode = args.strip_inbound
        return p

    arena = None
    if args.arena and os.path.exists(args.arena):
        arena = json.load(open(args.arena))

    # wait_connected=True keeps aioquic's retransmit timer arming the Initial;
    # we drive __aenter__ manually so we can bound the handshake with a timeout
    # without suppressing retransmission.
    mgr = connect(host, port, configuration=cfg, create_protocol=factory)
    try:
        proto = await asyncio.wait_for(mgr.__aenter__(), timeout=args.connect_timeout)
    except asyncio.TimeoutError:
        print(f"[net] handshake timed out after {args.connect_timeout}s — no server response "
              f"(instance expired / not yet live / wrong instance-id). Relaunch a fresh instance.",
              file=sys.stderr)
        try:
            await mgr.__aexit__(None, None, None)
        except Exception:
            pass
        return 3
    except ConnectionError as exc:
        print(f"[net] handshake refused: {exc!r} (ALPN/cert/instance issue)", file=sys.stderr)
        return 3
    try:
        # Cert pin (best-effort; CERT_NONE already let us connect, so a failed
        # extraction must NOT abort a live match — just warn).
        if args.cert_hash:
            der = _peer_cert_der(proto)
            if der is None:
                print("[warn] could not read peer DER cert for pin check; continuing", file=sys.stderr)
            else:
                got = hashlib.sha256(der).hexdigest().lower()
                if got != args.cert_hash.lower():
                    print(f"[warn] cert pin mismatch: got {got} want {args.cert_hash.lower()}; continuing", file=sys.stderr)
                else:
                    print(f"[ok] cert pin verified ({got[:16]}…)", file=sys.stderr)

        reader, writer = await proto.create_stream()
        # Join. The u16 after the tag is the PROTOCOL VERSION (server rejects with
        # "protocol version mismatch (server=11, client=N)" otherwise) — confirmed
        # by `movw $0xb,0x248(%rbx)` in client::net::run. Phase-1 mislabeled it
        # "variant/skin". Default 11.
        writer.write(pc.frame(pc.encode_join(args.name, key=args.key,
                                             variant=args.proto_version, deploy=args.deploy)))
        await writer.drain()
        if args.control:
            writer.write(pc.frame(pc.encode_control()))
            await writer.drain()

        # Policy loop at 64 Hz
        from snapshot_world import parse_world, RecordLayout, calibrate_record_layout
        import play_policy as policy

        layout = RecordLayout()
        pstate = policy.PolicyState()
        pcfg = policy.PolicyConfig()
        latest_world = None

        period = 1.0 / args.rate
        next_send = time.monotonic()
        deadline = time.monotonic() + args.seconds if args.seconds else None
        buf = b""
        log_fp = open(args.log_frames, "w") if args.log_frames else None
        snap_count = 0
        last_status = time.monotonic()
        print(f"[net] connected to {host}:{port}; joined as {args.name!r}", file=sys.stderr)
        while deadline is None or time.monotonic() < deadline:
            now = time.monotonic()
            if (args.play or args.validate_move) and now >= next_send:
                if args.validate_move:
                    # Movement probe: hold W while sweeping yaw, so we move in *some*
                    # direction regardless of walls. If our position never changes,
                    # stream-input is being ignored (try --input-channel datagram).
                    import math as _m
                    yaw = (pstate.tick * 0.02) % (2 * _m.pi)  # rotate ~1.28 rad/s
                    frame = pc.encode_input(pstate.tick, pc.BTN_FORWARD, yaw=yaw, pitch=0.0)
                    pstate.tick += 1
                elif latest_world is not None:
                    # feed the live smoothed RTT to the policy so it leads aim by the
                    # real network latency (snapshots are stale by ~RTT).
                    try:
                        rtt = getattr(getattr(proto._quic, "_loss", None), "_rtt_smoothed", 0.0) or 0.0
                        pstate.rtt = float(rtt)
                    except Exception:
                        pass
                    frame = policy.decide(latest_world, pstate, pcfg, arena=arena)
                else:
                    frame = pc.encode_input(pstate.tick, 0)  # idle until first snapshot
                    pstate.tick += 1
                if args.input_channel == "datagram":
                    proto._quic.send_datagram_frame(frame)  # raw, self-delimiting
                    proto.transmit()
                else:
                    writer.write(pc.frame(frame))
                    await writer.drain()
                next_send += period

            # Drain inbound QUIC DATAGRAMs (the Snapshot channel). These are raw
            # server-message payloads (tag + body), NOT length-prefixed.
            dgrams = getattr(proto, "rx_datagrams", None)
            if dgrams:
                batch, proto.rx_datagrams = dgrams, []
                for payload in batch:
                    # Datagrams are raw messages (tag at 0). If they turn out to be
                    # length-prefixed like stream frames, strip the prefix.
                    if len(payload) >= 8:
                        pre = int.from_bytes(payload[:4], "little")
                        inner = int.from_bytes(payload[4:8], "little")
                        if pre == len(payload) - 4 and 0 <= inner <= 7:
                            payload = payload[4:]
                    tag = int.from_bytes(payload[:4], "little") if len(payload) >= 4 else -1
                    if tag == 3:
                        try:
                            print("[reject]", payload[12:].decode("utf-8", "replace"), file=sys.stderr)
                        except Exception:
                            pass
                    if log_fp:
                        log_fp.write(json.dumps({"src": "dgram", "tag": tag, "len": len(payload),
                                                 "hex": payload.hex()}) + "\n")
                        log_fp.flush()
                    if tag == pc.TAG_SNAPSHOT:
                        snap_count += 1
                        try:
                            if not layout.confirmed and args.auto_calibrate:
                                cal = calibrate_record_layout(payload, args.arena)
                                if cal:
                                    layout = cal
                                    print(f"[calibrate] locked {cal.__dict__}", file=sys.stderr)
                            latest_world = parse_world(payload, layout=layout, me_id=args.me_id)
                        except Exception as exc:
                            if snap_count <= 3:
                                print({"snapshot_decode_error": str(exc), "hex": payload[:64].hex()},
                                      file=sys.stderr)

            try:
                chunk = await asyncio.wait_for(reader.read(65536), timeout=period / 2)
            except asyncio.TimeoutError:
                chunk = b""
            if chunk == b"" and reader.at_eof():
                break
            buf += chunk
            try:
                frames = pc.decode_frame_stream(buf)
                buf = b""
            except pc.DecodeError:
                continue
            for payload in frames:
                tag = int.from_bytes(payload[:4], "little") if len(payload) >= 4 else -1
                if log_fp:
                    log_fp.write(json.dumps({"src": "stream", "tag": tag, "len": len(payload), "hex": payload.hex()}) + "\n")
                    log_fp.flush()
                if tag == 3:  # ServerMessage::Reject: u32 tag, u64 len, utf8
                    print("[reject]", payload[12:].decode("utf-8", "replace"), file=sys.stderr)
                if tag == 0:  # roster -> auto-detect our player id by team name
                    from snapshot_world import parse_roster
                    roster = parse_roster(payload)
                    if roster:
                        for pid, nm in roster.items():
                            if nm == args.team_name:
                                if args.me_id != pid:
                                    print(f"[roster] me = id {pid} ({nm}); roster={roster}", file=sys.stderr)
                                args.me_id = pid
                if tag == pc.TAG_SNAPSHOT:
                    snap_count += 1
                    try:
                        if not layout.confirmed and args.auto_calibrate:
                            cal = calibrate_record_layout(payload, args.arena)
                            if cal:
                                layout = cal
                                print(f"[calibrate] locked {cal.__dict__}", file=sys.stderr)
                        latest_world = parse_world(payload, layout=layout, me_id=args.me_id)
                    except Exception as exc:
                        print({"snapshot_decode_error": str(exc)}, file=sys.stderr)
                else:
                    try:
                        print(pc.decode_server_message(payload, strict=False))
                    except Exception as exc:
                        print({"decode_error": str(exc), "hex": payload.hex()})
            now = time.monotonic()
            if now - last_status >= 1.0:
                last_status = now
                me = latest_world.me() if latest_world else None
                ne = len(latest_world.enemies()) if latest_world else 0
                tgt = pstate.target_pickup.kind if pstate.target_pickup else "-"
                mepos = tuple(round(c, 1) for c in me.pos) if me else None
                hp = me.raw.get("health") if me else None
                print(f"[t={pstate.tick}] snaps={snap_count} me_id={args.me_id} me={mepos} "
                      f"hp={hp} enemies={ne} target={tgt}", file=sys.stderr)
        if log_fp:
            log_fp.close()
        print(f"[net] done: {snap_count} snapshots seen", file=sys.stderr)
        writer.close()
        return 0
    finally:
        try:
            await mgr.__aexit__(None, None, None)
        except Exception:
            pass


def main(argv: Optional[list[str]] = None) -> int:
    ap = argparse.ArgumentParser(description="Headless QUIC client + router shim for Minions in 16k")
    ap.add_argument("--self-test", action="store_true", help="run all offline self-tests and exit")
    ap.add_argument("--remote", help="matchmaker host:port")
    ap.add_argument("--name", default="player")
    ap.add_argument("--key", help="per-match access key (goes in Join)")
    ap.add_argument("--variant", type=lambda x: int(x, 0), default=0)
    ap.add_argument("--proto-version", type=lambda x: int(x, 0), default=11,
                    help="protocol version (u16 after Join tag); server requires 11")
    ap.add_argument("--deploy", type=lambda x: int(x, 0), default=1)
    ap.add_argument("--instance-id", help="16-byte hex UDP-router prefix")
    ap.add_argument("--cert-hash", default=os.environ.get("MINIONS_CERTHASH"),
                    help="SHA-256 DER cert pin (hex)")
    ap.add_argument("--insecure", action="store_true", help="skip WebPKI (MINIONS_INSECURE)")
    ap.add_argument("--strip-inbound", choices=("auto", "always", "never"), default="auto",
                    help="inbound prefix handling (RE says shim does not strip; auto sniffs)")
    ap.add_argument("--control", action="store_true", help="send tag-2 control after join")
    ap.add_argument("--play", action="store_true", help="run the 64 Hz policy loop")
    ap.add_argument("--validate-move", action="store_true",
                    help="movement probe: hold forward + sweep yaw, print our position")
    ap.add_argument("--input-channel", choices=("stream", "datagram"), default="stream",
                    help="send Join/Input over the reliable stream or QUIC datagrams")
    ap.add_argument("--rate", type=float, default=64.0)
    ap.add_argument("--seconds", type=float, default=300.0, help="match length cap (0 = until close)")
    ap.add_argument("--me-id", type=lambda x: int(x, 0), default=None,
                    help="our roster id; auto-detected from the roster by --team-name")
    ap.add_argument("--team-name", default="procrastinators",
                    help="our team/display name in the roster (server maps it from --key)")
    ap.add_argument("--auto-calibrate", action="store_true",
                    help="lock the record layout from the first live Snapshot")
    ap.add_argument("--arena", default=os.path.join(os.path.dirname(__file__), "arena_pickups.json"))
    ap.add_argument("--log-frames", help="append every inbound frame as JSONL to this path")
    ap.add_argument("--connect-timeout", type=float, default=8.0, help="fail fast if no handshake")
    args = ap.parse_args(argv)

    if args.self_test:
        pc._self_test()
        import snapshot_world, play_policy
        # snapshot_world self-test (calibration + parse)
        import struct
        def mkrec(pid, pos):
            b = bytearray(0x26)
            b[0x00] = pid
            struct.pack_into("<iii", b, 0x01, *(round(c * 65536) for c in pos))
            struct.pack_into("<I", b, 0x15, 100)
            return bytes(b)
        payload = struct.pack("<IIIQ", pc.TAG_SNAPSHOT, 7, 0, 2) + \
            mkrec(3, (-26.0, 0.0, -14.0)) + mkrec(2, (2.53, 16.3, -2.66)) + struct.pack("<QQ", 0, 0)
        ws = snapshot_world.parse_world(payload, me_id=3)
        assert ws.tick == 7 and ws.me().id == 3 and abs(ws.me().pos[0] + 26.0) < 1e-2
        assert abs(ws.players[1].pos[1] - 16.3) < 1e-2
        play_policy._self_test()
        print(f"transport: ALPN={ALPN!r}, prepend={PREPEND_LEN}B instance_id, rate=64Hz")
        print("self-test ok")
        return 0

    if not args.remote:
        print("NEED LIVE INSTANCE: operator must launch an instance and paste the matchmaker "
              "--remote/--key/--instance-id/--cert-hash line. No instance is wired up; refusing "
              "to guess credentials.", file=sys.stderr)
        return 2
    return asyncio.run(_run_live(args))


if __name__ == "__main__":
    raise SystemExit(main())
