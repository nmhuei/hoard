#!/usr/bin/env python3
import audioop
import struct
import sys
import wave
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import parse_pcap

RATE = 8000


def ulaw_samples(payload):
    pcm = audioop.ulaw2lin(payload, 2)
    return list(struct.unpack("<" + "h" * (len(pcm) // 2), pcm))


def write_wav(path, vals):
    if not vals:
        vals = [0]
    peak = max(1, max(abs(x) for x in vals))
    scale = min(1.0, 30000 / peak)
    data = b"".join(struct.pack("<h", max(-32768, min(32767, int(x * scale)))) for x in vals)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(RATE)
        w.writeframes(data)


def put(mix, pos, vals):
    need = pos + len(vals)
    if need > len(mix):
        mix.extend([0] * (need - len(mix)))
    for i, v in enumerate(vals):
        x = mix[pos + i] + v
        if x > 32767:
            x = 32767
        elif x < -32768:
            x = -32768
        mix[pos + i] = x


def main():
    pcap = Path("solve/attempt-codex-01/work/extracted/B51BAB1F23694A95D6E5665737688F08.pcap")
    out = Path("solve/attempt-codex-01/timed_recon")
    out.mkdir(exist_ok=True)

    packets = []
    first_ts = None
    for no, cap_ts, pkt in parse_pcap.read_packets(pcap):
        l3 = parse_pcap.parse_l3(pkt)
        if not l3:
            continue
        proto, src, dst, l4 = l3
        if proto != 17:
            continue
        u = parse_pcap.parse_udp(l4)
        if not u:
            continue
        sp, dp, payload = u
        ri = parse_pcap.rtp_info(payload)
        if not ri:
            continue
        pt, seq, rtp_ts, ssrc, marker, body = ri
        if pt != 0:
            continue
        if first_ts is None:
            first_ts = cap_ts
        packets.append((no, cap_ts, src, sp, dst, dp, ssrc, seq, rtp_ts, body))

    directions = {
        "local_to_remote": lambda p: p[2].startswith("10."),
        "remote_to_local": lambda p: not p[2].startswith("10."),
        "both": lambda p: True,
    }
    for name, pred in directions.items():
        mix = []
        selected = [p for p in packets if pred(p)]
        for p in selected:
            no, cap_ts, src, sp, dst, dp, ssrc, seq, rtp_ts, body = p
            pos = int(round((cap_ts - first_ts) * RATE))
            put(mix, pos, ulaw_samples(body))
        write_wav(out / f"{name}_timed.wav", mix)
        print(f"{name}: packets={len(selected)} seconds={len(mix)/RATE:.3f} file={out/name}_timed.wav")

    # Also reconstruct each remote SSRC by capture time with real gaps.
    for ssrc in sorted({p[6] for p in packets if not p[2].startswith("10.")}):
        mix = []
        selected = [p for p in packets if p[6] == ssrc and not p[2].startswith("10.")]
        for p in selected:
            pos = int(round((p[1] - first_ts) * RATE))
            put(mix, pos, ulaw_samples(p[9]))
        write_wav(out / f"remote_ssrc_{ssrc:x}_timed.wav", mix)
        print(f"remote ssrc={ssrc:x}: packets={len(selected)} seconds={len(mix)/RATE:.3f}")


if __name__ == "__main__":
    main()
