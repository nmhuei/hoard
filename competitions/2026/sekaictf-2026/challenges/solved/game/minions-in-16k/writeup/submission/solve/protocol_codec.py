#!/usr/bin/env python3
"""
Offline wire-codec helper for SECCON/SEKAI "Minions in 16k" handout.

This file intentionally does not contact a remote service.  It encodes the
client frames recovered from client_linux::net::write_msg and decodes the
static prefix of server tag-6 Snapshot messages recovered from protocol::decode.

Wire framing on each QUIC stream write is:

    u32le payload_len || payload

Client payload tags recovered from write_msg:

    tag 0 Join:    u32 tag, u16 variant, u64 name_len, name bytes,
                   u8 key_present, [u64 key_len, key bytes], u8 deploy
    tag 1 Input:   u32 tag, u64 tick/player-counter, u16 buttons,
                   i32 yaw_fixed, i32 pitch_fixed        (22 bytes total)
    tag 2 Control: u32 tag only

The look values are produced by client::send_input as signed fixed-point:

    fixed = trunc_toward_zero(f32(look_axis) * 65536.0)

with NaN mapped to 0 and high positive saturation to INT32_MAX.
"""

from __future__ import annotations

import argparse
import binascii
import json
import math
import struct
import sys
from dataclasses import dataclass
from typing import Any, Iterable

MAX_MESSAGE_LEN = 0x10000

TAG_JOIN = 0
TAG_INPUT = 1
TAG_CONTROL = 2
TAG_SNAPSHOT = 6

# Button bits — CONFIRMED from sim::world::World::advance wishdir decode
# (asm 0x2959d1b-0x2959d6f, see re/SIM_SPEC.md). The server is the authority:
#   0x0002 -> +(sin,cos) = FORWARD ;  0x0001 -> -(sin,cos) = BACKWARD
#   0x0004 -> (-cos,+sin) = strafe LEFT ;  0x0008 -> (+cos,-sin) = strafe RIGHT
#   0x0010 = jump ; 0x0020 = fire ; 0x0040 = crouch
# NOTE: the phase-1 client::send_input RE had FORWARD/BACKWARD swapped; that made
# the yaw_offset learner absorb a 180 deg, so movement worked but the FIRE RAY
# (which uses the yaw we send) pointed 180 deg away -> we shot backwards, ~0 kills.
BTN_FORWARD = 0x0002        # KeyW  (server: +facing)
BTN_BACKWARD = 0x0001       # KeyS  (server: -facing)
BTN_LEFT = 0x0004           # KeyA
BTN_RIGHT = 0x0008          # KeyD
BTN_JUMP = 0x0010           # Space
BTN_PRIMARY = 0x0020        # MouseButton::Left, gated by MouseCaptured
BTN_CTRL_SHIFT = 0x0040     # ControlLeft/Right or ShiftLeft/Right (crouch)

BUTTONS = {
    "w": BTN_FORWARD,
    "forward": BTN_FORWARD,
    "s": BTN_BACKWARD,
    "back": BTN_BACKWARD,
    "backward": BTN_BACKWARD,
    "a": BTN_LEFT,
    "left": BTN_LEFT,
    "d": BTN_RIGHT,
    "right": BTN_RIGHT,
    "space": BTN_JUMP,
    "jump": BTN_JUMP,
    "mouse1": BTN_PRIMARY,
    "fire": BTN_PRIMARY,
    "primary": BTN_PRIMARY,
    "ctrl": BTN_CTRL_SHIFT,
    "shift": BTN_CTRL_SHIFT,
    "modifier": BTN_CTRL_SHIFT,
}

# Bevy KeyCode discriminants observed while mapping the ButtonInput checks.
KEYCODE_DISCRIMINANTS = {
    "KeyA": 0x14,
    "KeyD": 0x17,
    "KeyS": 0x26,
    "KeyW": 0x2A,
    "ControlLeft": 0x38,
    "ControlRight": 0x39,
    "ShiftLeft": 0x3D,
    "ShiftRight": 0x3E,
    "Space": 0x3F,
}

# Pickup / weapon kind enum, index 0..9.  Recovered byte-exact from the serde
# `variant index 0 <= i < 10` table in client_linux .rodata (@~0x105d6c0):
#   "quad_damagehastebananahealthflamethrowershotgunrocket_launcherarmormega_healthserum"
# This concatenation order IS the wire discriminant order.
PICKUP_KINDS = [
    "quad_damage",      # 0
    "haste",            # 1
    "banana",           # 2
    "health",           # 3
    "flamethrower",     # 4
    "shotgun",          # 5
    "rocket_launcher",  # 6
    "armor",            # 7
    "mega_health",      # 8
    "serum",            # 9
]

# Server message variants present as symbols/strings: ServerMessage::{PlayerJoined,
# Events, Reject, ...} plus the hand-written tag-6 Snapshot.  protocol::decode
# accepts tags 0..7; only tag 6 has a manual branch (the rest go through generic
# serde).  Snapshot is "struct Snapshot with 5 elements"; the player roster
# element is "struct RosterEntry with 7 elements" (named fields seen: id, pos,
# dir, active, ...); kill/damage events carry fields "victim", "reason".
SNAPSHOT_ELEMENT_COUNT = 5
ROSTERENTRY_ELEMENT_COUNT = 7


class DecodeError(ValueError):
    """Raised when a local decode would violate the recovered wire grammar."""


def _f32(value: float) -> float:
    """Round a Python float through IEEE-754 single precision."""
    return struct.unpack("<f", struct.pack("<f", float(value)))[0]


def look_to_fixed(value: float) -> int:
    """Convert a yaw/pitch axis to the i32 value sent by client::send_input.

    The binary multiplies f32 look by 65536.0, maps NaN to 0, saturates values
    above 2147483520.0 to INT32_MAX, and then uses cvttss2si (truncate toward
    zero).  Very negative overflow is represented here as INT32_MIN, which is
    the architectural saturated/error value for this conversion path.
    """
    try:
        v = _f32(value)
    except (OverflowError, ValueError):
        return 0
    if math.isnan(v):
        return 0
    try:
        scaled = _f32(v * _f32(65536.0))
    except (OverflowError, ValueError):
        return 0x7FFFFFFF if v > 0 else -0x80000000
    if math.isnan(scaled):
        return 0
    if scaled > _f32(2147483520.0):
        return 0x7FFFFFFF
    if scaled < -2147483648.0:
        return -0x80000000
    return int(scaled)  # Python int() truncates toward zero.


def parse_buttons(items: Iterable[str] | str | int) -> int:
    """Parse a comma-separated or iterable set of button names to the bitfield."""
    if isinstance(items, int):
        if not 0 <= items <= 0xFFFF:
            raise ValueError("button integer must fit in u16")
        return items
    if isinstance(items, str):
        text = items.strip()
        if not text:
            return 0
        if text.lower().startswith("0x"):
            return parse_buttons(int(text, 16))
        if text.isdigit():
            return parse_buttons(int(text, 10))
        names = [part.strip().lower() for part in text.split(",") if part.strip()]
    else:
        names = [str(part).strip().lower() for part in items if str(part).strip()]
    bits = 0
    for name in names:
        try:
            bits |= BUTTONS[name]
        except KeyError as exc:
            valid = ", ".join(sorted(BUTTONS))
            raise ValueError(f"unknown button {name!r}; valid aliases: {valid}") from exc
    return bits


def _encode_string(s: str | bytes) -> bytes:
    data = s if isinstance(s, bytes) else s.encode("utf-8")
    return struct.pack("<Q", len(data)) + data


def encode_join(name: str = "player", key: str | bytes | None = None,
                variant: int = 0, deploy: int = 0) -> bytes:
    """Encode ClientMessage::Join / handshake payload (wire tag 0)."""
    if not 0 <= variant <= 0xFFFF:
        raise ValueError("variant must fit in u16")
    if not 0 <= deploy <= 0xFF:
        raise ValueError("deploy byte must fit in u8")
    out = bytearray()
    out += struct.pack("<I", TAG_JOIN)
    out += struct.pack("<H", variant)
    out += _encode_string(name)
    if key is None:
        out += b"\x00"
    else:
        out += b"\x01"
        out += _encode_string(key)
    out += struct.pack("<B", deploy)
    if len(out) > MAX_MESSAGE_LEN:
        raise ValueError("encoded join exceeds 0x10000-byte protocol limit")
    return bytes(out)


def encode_input(tick: int, buttons: int | str | Iterable[str],
                 yaw: float = 0.0, pitch: float = 0.0,
                 yaw_fixed: int | None = None,
                 pitch_fixed: int | None = None) -> bytes:
    """Encode ClientMessage::Input payload (wire tag 1, exactly 22 bytes)."""
    if not 0 <= tick <= 0xFFFFFFFFFFFFFFFF:
        raise ValueError("tick/player-counter must fit in u64")
    button_bits = parse_buttons(buttons)
    yf = look_to_fixed(yaw) if yaw_fixed is None else int(yaw_fixed)
    pf = look_to_fixed(pitch) if pitch_fixed is None else int(pitch_fixed)
    if not -0x80000000 <= yf <= 0x7FFFFFFF:
        raise ValueError("yaw_fixed must fit in i32")
    if not -0x80000000 <= pf <= 0x7FFFFFFF:
        raise ValueError("pitch_fixed must fit in i32")
    payload = struct.pack("<IQHii", TAG_INPUT, tick, button_bits, yf, pf)
    assert len(payload) == 22
    return payload


def encode_control() -> bytes:
    """Encode ClientMessage::Control payload (wire tag 2)."""
    return struct.pack("<I", TAG_CONTROL)


def frame(payload: bytes) -> bytes:
    """Prefix a payload with the little-endian u32 length used by write_msg."""
    if len(payload) > MAX_MESSAGE_LEN:
        raise ValueError("payload exceeds 0x10000-byte protocol limit")
    return struct.pack("<I", len(payload)) + payload


def decode_frame_stream(data: bytes) -> list[bytes]:
    """Split concatenated length-prefixed stream data into payloads."""
    off = 0
    frames: list[bytes] = []
    while off < len(data):
        if len(data) - off < 4:
            raise DecodeError(f"trailing {len(data) - off} byte(s) before frame length")
        size = struct.unpack_from("<I", data, off)[0]
        off += 4
        if size > MAX_MESSAGE_LEN:
            raise DecodeError(f"frame length 0x{size:x} exceeds 0x{MAX_MESSAGE_LEN:x}")
        end = off + size
        if end > len(data):
            raise DecodeError(f"truncated frame: need {size} bytes, have {len(data) - off}")
        frames.append(data[off:end])
        off = end
    return frames


@dataclass
class Cursor:
    data: bytes
    off: int = 0

    def need(self, n: int) -> None:
        if n < 0 or self.off + n > len(self.data):
            raise DecodeError(f"truncated at offset {self.off}: need {n} byte(s), have {len(self.data) - self.off}")

    def read_u8(self) -> int:
        self.need(1)
        v = self.data[self.off]
        self.off += 1
        return v

    def read_u16(self) -> int:
        self.need(2)
        v = struct.unpack_from("<H", self.data, self.off)[0]
        self.off += 2
        return v

    def read_u32(self) -> int:
        self.need(4)
        v = struct.unpack_from("<I", self.data, self.off)[0]
        self.off += 4
        return v

    def read_i32(self) -> int:
        self.need(4)
        v = struct.unpack_from("<i", self.data, self.off)[0]
        self.off += 4
        return v

    def read_u64(self) -> int:
        self.need(8)
        v = struct.unpack_from("<Q", self.data, self.off)[0]
        self.off += 8
        return v

    def read_bytes(self, n: int) -> bytes:
        self.need(n)
        v = self.data[self.off:self.off + n]
        self.off += n
        return v


def _decode_entity_record(c: Cursor, strict: bool) -> dict[str, Any]:
    start = c.off
    f00 = c.read_u8()
    f01 = c.read_u32()
    f05 = c.read_u64()
    f13 = c.read_u32()
    f17 = c.read_u32()
    f21 = c.read_u8()
    f22 = c.read_u16()
    f24 = c.read_u8()
    if strict and f24 >= 2:
        raise DecodeError(f"entity bool/option byte at record+24 is {f24}, expected < 2")
    f25 = c.read_u16()
    f27 = c.read_u16()
    f29 = c.read_u32()
    if strict and f29 >= 4:
        raise DecodeError(f"entity enum/u32 at record+29 is {f29}, expected < 4")
    f33 = c.read_u16()
    f35 = c.read_u8()
    f36 = c.read_u16()
    assert c.off - start == 0x26
    return {
        "off": start,
        "kind_u8_00": f00,
        "id_u32_01": f01,
        "raw_u64_05": f05,
        "raw_u32_13": f13,
        "raw_u32_17": f17,
        "raw_u8_21": f21,
        "raw_u16_22": f22,
        "bool_or_option_u8_24": f24,
        "raw_u16_25": f25,
        "raw_u16_27": f27,
        "enum_u32_29_lt4": f29,
        "raw_u16_33": f33,
        "raw_u8_35": f35,
        "raw_u16_36": f36,
    }


def _decode_event_record(c: Cursor) -> dict[str, Any]:
    start = c.off
    e00 = c.read_u16()
    vals = [c.read_u32() for _ in range(6)]
    assert c.off - start == 26
    return {
        "off": start,
        "u16_00": e00,
        "u32_02": vals[0],
        "u32_06": vals[1],
        "u32_10": vals[2],
        "u32_14": vals[3],
        "u32_18": vals[4],
        "u32_22": vals[5],
    }


def _guard_count(label: str, count: int, cap: int) -> None:
    if count > cap:
        raise DecodeError(f"{label} count {count} exceeds recovered allocation cap {cap}")


def decode_snapshot_prefix(payload: bytes, *, strict: bool = True) -> dict[str, Any]:
    """Decode the statically recovered prefix of a tag-6 server Snapshot.

    The tag-6 branch reads u32 tag, u32 snapshot_tick, skips/preserves a u32 at
    offset 8, then manually decodes three length-prefixed collections.  The
    remaining bytes are returned as tail_raw_hex because the branch then calls a
    generic serde SeqAccess path whose exact record shape still needs live or
    deeper static confirmation.
    """
    c = Cursor(payload)
    tag = c.read_u32()
    if tag != TAG_SNAPSHOT:
        raise DecodeError(f"not a tag-6 Snapshot payload: tag={tag}")
    tick = c.read_u32()
    unknown_at_8 = c.read_u32()

    entity_count = c.read_u64()
    _guard_count("entity", entity_count, 0x71C7)
    entities = [_decode_entity_record(c, strict) for _ in range(entity_count)]

    event_count = c.read_u64()
    _guard_count("event/vector2", event_count, 0x9249)
    events = [_decode_event_record(c) for _ in range(event_count)]

    active_count = c.read_u64()
    _guard_count("bool/vector3", active_count, 0x100000)
    flags = []
    for i in range(active_count):
        b = c.read_u8()
        if strict and b >= 2:
            raise DecodeError(f"bool/vector3 byte {i} is {b}, expected < 2")
        flags.append(b)

    tail = c.data[c.off:]
    return {
        "tag": tag,
        "kind": "Snapshot",
        "snapshot_tick_u32_04": tick,
        "unknown_u32_08": unknown_at_8,
        "entity_count": entity_count,
        "entities": entities,
        "event_count": event_count,
        "events_or_vec2": events,
        "bool_count": active_count,
        "bools_or_vec3": flags,
        "tail_len": len(tail),
        "tail_raw_hex": tail.hex(),
    }


def decode_server_message(payload: bytes, *, strict: bool = True) -> dict[str, Any]:
    """Best-effort server payload decoder for tags visible in protocol::decode."""
    if len(payload) > MAX_MESSAGE_LEN:
        raise DecodeError(f"server payload length 0x{len(payload):x} exceeds 0x{MAX_MESSAGE_LEN:x}")
    if len(payload) < 4:
        raise DecodeError("server payload shorter than tag")
    tag = struct.unpack_from("<I", payload, 0)[0]
    if tag > 7:
        raise DecodeError(f"invalid server tag {tag}; recovered decoder accepts 0..7")
    if tag == TAG_SNAPSHOT:
        return decode_snapshot_prefix(payload, strict=strict)
    if tag == 2:
        c = Cursor(payload, 4)
        return {"tag": tag, "manual_u8_04": c.read_u8(), "manual_u16_05": c.read_u16(), "tail_raw_hex": c.data[c.off:].hex()}
    if tag == 5:
        c = Cursor(payload, 4)
        return {"tag": tag, "manual_u8_04": c.read_u8(), "tail_raw_hex": c.data[c.off:].hex()}
    return {"tag": tag, "raw_tail_hex": payload[4:].hex(), "note": "tag shape uses serde/bincode path; not fully named offline"}


def _hex_to_bytes(s: str) -> bytes:
    text = "".join(s.split())
    if text.lower().startswith("0x"):
        text = text[2:]
    try:
        return bytes.fromhex(text)
    except ValueError as exc:
        raise argparse.ArgumentTypeError(str(exc)) from exc


def _print_hex(data: bytes) -> None:
    print(data.hex())


def _self_test() -> None:
    # Fixed-point conversion examples.
    assert look_to_fixed(0.0) == 0
    assert look_to_fixed(1.0) == 65536
    assert look_to_fixed(-2.0) == -131072
    assert look_to_fixed(float("nan")) == 0

    # Join without a key: tag, variant, name string, key-present=0, deploy.
    join = encode_join("p", variant=0x1234, deploy=1)
    assert join.hex() == "0000000034120100000000000000700001", join.hex()
    assert frame(join).hex() == "11000000" + join.hex()

    # Join with a key.
    join_key = encode_join("p", key="k", variant=0, deploy=0)
    assert join_key.hex() == "0000000000000100000000000000700101000000000000006b00", join_key.hex()

    # Input: tag=1, tick=1, buttons=0x1234, yaw=+1, pitch=-2.
    inp = encode_input(1, 0x1234, yaw=1.0, pitch=-2.0)
    assert len(inp) == 22
    assert inp.hex() == "0100000001000000000000003412000001000000feff", inp.hex()
    assert frame(inp).hex() == "16000000" + inp.hex()

    assert encode_input(7, "w,a,space,mouse1")[12:14] == struct.pack("<H", BTN_FORWARD | BTN_LEFT | BTN_JUMP | BTN_PRIMARY)
    assert encode_control().hex() == "02000000"

    # Minimal synthetic snapshot with zero counts and no generic tail.
    snap = struct.pack("<IIIQQQ", TAG_SNAPSHOT, 0x99, 0, 0, 0, 0)
    decoded = decode_server_message(snap)
    assert decoded["kind"] == "Snapshot"
    assert decoded["snapshot_tick_u32_04"] == 0x99
    assert decoded["tail_len"] == 0

    # Length stream split.
    assert decode_frame_stream(frame(encode_control()) + frame(inp)) == [encode_control(), inp]

    # Recovered serde enum: 10 pickup kinds, fixed discriminant order.
    assert len(PICKUP_KINDS) == 10
    assert PICKUP_KINDS[0] == "quad_damage" and PICKUP_KINDS[6] == "rocket_launcher"
    assert PICKUP_KINDS[8] == "mega_health" and PICKUP_KINDS[9] == "serum"
    print("self-test ok")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Offline Minions in 16k wire codec")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("self-test", help="run local codec checks")

    p = sub.add_parser("encode-join", help="encode a tag-0 join payload")
    p.add_argument("--name", default="player")
    p.add_argument("--key")
    p.add_argument("--variant", type=lambda x: int(x, 0), default=0)
    p.add_argument("--deploy", type=lambda x: int(x, 0), default=0)
    p.add_argument("--frame", action="store_true", help="include u32 length prefix")

    p = sub.add_parser("encode-input", help="encode a tag-1 input payload")
    p.add_argument("--tick", type=lambda x: int(x, 0), required=True)
    p.add_argument("--buttons", default="0", help="u16 integer or comma names: w,a,space,mouse1,shift")
    p.add_argument("--yaw", type=float, default=0.0)
    p.add_argument("--pitch", type=float, default=0.0)
    p.add_argument("--yaw-fixed", type=lambda x: int(x, 0))
    p.add_argument("--pitch-fixed", type=lambda x: int(x, 0))
    p.add_argument("--frame", action="store_true")

    p = sub.add_parser("encode-control", help="encode a tag-2 control payload")
    p.add_argument("--frame", action="store_true")

    p = sub.add_parser("decode-server-hex", help="decode a server payload from hex")
    p.add_argument("hex", type=_hex_to_bytes)
    p.add_argument("--non-strict", action="store_true")

    args = parser.parse_args(argv)
    if args.cmd == "self-test":
        _self_test()
        return 0
    if args.cmd == "encode-join":
        data = encode_join(args.name, key=args.key, variant=args.variant, deploy=args.deploy)
        _print_hex(frame(data) if args.frame else data)
        return 0
    if args.cmd == "encode-input":
        data = encode_input(args.tick, args.buttons, yaw=args.yaw, pitch=args.pitch,
                            yaw_fixed=args.yaw_fixed, pitch_fixed=args.pitch_fixed)
        _print_hex(frame(data) if args.frame else data)
        return 0
    if args.cmd == "encode-control":
        data = encode_control()
        _print_hex(frame(data) if args.frame else data)
        return 0
    if args.cmd == "decode-server-hex":
        print(json.dumps(decode_server_message(args.hex, strict=not args.non_strict), indent=2, sort_keys=True))
        return 0
    raise AssertionError(args.cmd)


if __name__ == "__main__":
    raise SystemExit(main())
