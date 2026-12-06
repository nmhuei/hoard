#!/usr/bin/env python3
from __future__ import annotations

import bz2
import hashlib
import itertools
import re
import struct
import sys
import zlib
from collections import defaultdict
from pathlib import Path

TARGET_MD5 = "0b95495176f49f2dab8a2d9c26a41ecc"
DEFAULT_REPLAY = Path(__file__).resolve().parents[2] / "handout" / "misc_deadgame2" / "DeadGame2.SC2Replay"
MASK = 0xFFFFFFFF

# ---- minimal MPQ support for this replay ----
CRYPT = [0] * 0x500
seed = 0x00100001
for i in range(0x100):
    for j in range(5):
        seed = (seed * 125 + 3) % 0x2AAAAB
        t1 = (seed & 0xFFFF) << 16
        seed = (seed * 125 + 3) % 0x2AAAAB
        t2 = seed & 0xFFFF
        CRYPT[j * 0x100 + i] = (t1 | t2) & MASK


def mpq_hash(s: str, hash_type: int) -> int:
    seed1 = 0x7FED7FED
    seed2 = 0xEEEEEEEE
    for ch in s.upper():
        c = ord(ch)
        seed1 = (CRYPT[(hash_type << 8) + c] ^ ((seed1 + seed2) & MASK)) & MASK
        seed2 = (c + seed1 + seed2 + ((seed2 << 5) & MASK) + 3) & MASK
    return seed1


def mpq_decrypt(data: bytes, key: int) -> bytes:
    assert len(data) % 4 == 0
    out = bytearray()
    seed1 = key & MASK
    seed2 = 0xEEEEEEEE
    for (val,) in struct.iter_unpack("<I", data):
        seed2 = (seed2 + CRYPT[0x400 + (seed1 & 0xFF)]) & MASK
        plain = (val ^ ((seed1 + seed2) & MASK)) & MASK
        seed1 = ((((~seed1) & MASK) << 21) + 0x11111111 | (seed1 >> 11)) & MASK
        seed1 &= MASK
        seed2 = (plain + seed2 + ((seed2 << 5) & MASK) + 3) & MASK
        out += struct.pack("<I", plain)
    return bytes(out)


def parse_mpq_tables(blob: bytes):
    base = blob.find(b"MPQ\x1a")
    if base < 0:
        raise RuntimeError("MPQ signature not found")
    sig, hsize, asize, ver, block_exp, hpos, bpos, hcount, bcount = struct.unpack_from(
        "<4sIIHHIIII", blob, base
    )
    hash_raw = blob[base + hpos : base + hpos + hcount * 16]
    block_raw = blob[base + bpos : base + bpos + bcount * 16]
    hash_plain = mpq_decrypt(hash_raw, mpq_hash("(hash table)", 3))
    block_plain = mpq_decrypt(block_raw, mpq_hash("(block table)", 3))
    hashes = [struct.unpack_from("<IIHHI", hash_plain, i * 16) for i in range(hcount)]
    blocks = [struct.unpack_from("<IIII", block_plain, i * 16) for i in range(bcount)]
    return base, hashes, blocks


def lookup_file(hashes, name: str):
    hcount = len(hashes)
    ha = mpq_hash(name, 1)
    hb = mpq_hash(name, 2)
    idx = mpq_hash(name, 0) & (hcount - 1)
    i = idx
    while True:
        a, b, locale, platform, block_index = hashes[i]
        if block_index == 0xFFFFFFFF:
            return None
        if block_index != 0xFFFFFFFE and a == ha and b == hb:
            return block_index
        i = (i + 1) % hcount
        if i == idx:
            return None


def decompress_mpq_unit(raw: bytes, usize: int, flags: int) -> bytes:
    # This replay stores every file as a single unit.  Some files have csize == fsize
    # despite the compression flag; those are already plain bytes.
    if usize == 0:
        return b""
    if len(raw) == usize:
        return raw
    mask, body = raw[0], raw[1:]
    if mask & 0x10:
        return bz2.decompress(body)
    if mask & 0x02:
        return zlib.decompress(body)
    # Fallbacks for odd MPQ writers.
    for candidate in (raw, body):
        for fn in (zlib.decompress, bz2.decompress):
            try:
                return fn(candidate)
            except Exception:
                pass
    raise RuntimeError(f"unknown compression mask {mask:#x}")


def extract_mpq_file(replay: Path, name: str) -> bytes:
    blob = replay.read_bytes()
    base, hashes, blocks = parse_mpq_tables(blob)
    bi = lookup_file(hashes, name)
    if bi is None:
        raise FileNotFoundError(name)
    fpos, csize, fsize, flags = blocks[bi]
    raw = blob[base + fpos : base + fpos + csize]
    return decompress_mpq_unit(raw, fsize, flags)


# ---- Blizzard versioned event decoder for tracker.events ----
class VersionedDecoder:
    def __init__(self, data: bytes):
        self.data = data
        self.pos = 0

    def eof(self) -> bool:
        return self.pos >= len(self.data)

    def tell(self) -> int:
        return self.pos

    def read(self, n: int) -> bytes:
        if self.pos + n > len(self.data):
            raise EOFError("versioned decoder ran past EOF")
        out = self.data[self.pos : self.pos + n]
        self.pos += n
        return out

    def u8(self) -> int:
        return self.read(1)[0]

    def vint(self) -> int:
        b = self.u8()
        sign = b & 1
        result = (b >> 1) & 0x3F
        shift = 6
        while b & 0x80:
            b = self.u8()
            result |= (b & 0x7F) << shift
            shift += 7
        return -result if sign else result

    def instance(self):
        tag = self.u8()
        if tag == 0:  # array
            return [self.instance() for _ in range(self.vint())]
        if tag == 1:  # bit array
            nbits = self.vint()
            return {"bitarray_bits": nbits, "data": self.read((nbits + 7) // 8)}
        if tag == 2:  # blob
            return self.read(self.vint())
        if tag == 3:  # choice
            return ("choice", self.vint(), self.instance())
        if tag == 4:  # optional
            return self.instance() if self.u8() else None
        if tag == 5:  # struct
            return {"struct": [(self.vint(), self.instance()) for _ in range(self.vint())]}
        if tag == 6:
            return self.u8()
        if tag == 7:
            return struct.unpack("<I", self.read(4))[0]
        if tag == 8:
            return struct.unpack("<Q", self.read(8))[0]
        if tag == 9:
            return self.vint()
        raise ValueError(f"bad versioned tag {tag:#x} at {self.pos - 1:#x}")


def as_struct(obj):
    return {k: v for k, v in obj["struct"]} if isinstance(obj, dict) and "struct" in obj else obj


def tracker_events(data: bytes):
    dec = VersionedDecoder(data)
    gameloop = 0
    while not dec.eof():
        delta_choice = dec.instance()
        event_id = dec.instance()
        payload = as_struct(dec.instance())
        delta = delta_choice[2] if isinstance(delta_choice, tuple) and delta_choice[0] == "choice" else delta_choice
        gameloop += delta
        yield gameloop, event_id, payload


def parse_messages(data: bytes):
    """Return the visible chat strings with exact blob lengths.

    The fake flag-like chat is length 12: 'SeKaiCTF{lol'.  The following byte is
    a header byte 0x29, which looks like ')' in an ASCII strings dump but is not
    part of the message.
    """
    pos = data.find(b"Hello!!") - 5
    if pos < 0:
        raise RuntimeError("could not find first chat message")
    messages = []
    while pos + 5 <= len(data):
        msg_len = data[pos + 4]
        start = pos + 5
        # One message from player 2 has an extra zero byte before the blob length.
        if msg_len == 0 and pos + 6 <= len(data):
            msg_len = data[pos + 5]
            start = pos + 6
        msg = data[start : start + msg_len]
        if len(msg) != msg_len:
            break
        try:
            text = msg.decode("utf-8")
        except UnicodeDecodeError:
            break
        messages.append(text)
        pos = start + msg_len
    return messages


def hidden_death_points(tracker: bytes):
    """Collect owner-2 Probe death positions in the three late text loops."""
    state = {}
    deaths = defaultdict(list)
    for gl, event_id, p in tracker_events(tracker):
        if not isinstance(p, dict):
            continue
        if event_id in (1, 6):  # UnitBorn / UnitInit
            tag = p.get(0)
            unit_type = p.get(2)
            state[tag] = {"type": unit_type, "owner": p.get(3)}
        elif event_id == 4:  # UnitTypeChanged
            tag = p.get(0)
            if tag in state:
                state[tag]["type"] = p.get(2)
        elif event_id == 2:  # UnitDied
            tag = p.get(0)
            st = state.get(tag, {})
            if st.get("owner") == 2 and st.get("type") == b"Probe":
                deaths[gl].append((p.get(3), p.get(4)))
            state.pop(tag, None)
    # The deliberate text is three late loops with many Probe deaths.
    return {gl: pts for gl, pts in deaths.items() if gl > 70000 and len(pts) >= 20}


def render_points(points):
    xs = sorted({x for x, y in points})
    ys = list(range(max(y for x, y in points), min(y for x, y in points) - 1, -1))
    xmin, xmax = min(xs), max(xs)
    s = set(points)
    return "\n".join("".join("#" if (x, y) in s else "." for x in range(xmin, xmax + 1)) for y in ys)


def main() -> int:
    replay = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_REPLAY
    message_events = extract_mpq_file(replay, "replay.message.events")
    tracker = extract_mpq_file(replay, "replay.tracker.events")

    messages = parse_messages(message_events)
    print("chat messages:")
    for m in messages:
        print("  ", repr(m))

    text_points = hidden_death_points(tracker)
    print("\nlate Probe-death position text:")
    for gl in sorted(text_points):
        print(f"loop {gl}, {len(text_points[gl])} points")
        print(render_points(text_points[gl]))
        print()

    fake_prefix = next(m for m in messages if m.startswith("SeKaiCTF{"))
    body_prefix = fake_prefix.split("{", 1)[1]  # 'lol'
    body_prefix += next(m for m in messages if m == "_fl2g_")  # -> 'lol_fl2g_'
    gg = next(m for m in messages if m == "GG")

    # The first two position words are unambiguous in the grids: EN and TARO.
    # The last grid is a four-letter word; use the provided MD5 to resolve the
    # remaining OCR ambiguity directly from the flag format.
    for chars in itertools.product("ABCDEFGHIJKLMNOPQRSTUVWXYZ", repeat=4):
        last_word = "".join(chars)
        body = f"{body_prefix}EN_TARO_{last_word}_{gg}"
        flag = f"SeKaiCTF{{{body}}}"
        if hashlib.md5(flag.encode()).hexdigest() == TARGET_MD5:
            print("flag:", flag)
            print("md5 :", hashlib.md5(flag.encode()).hexdigest())
            return 0

    raise RuntimeError("no candidate matched target MD5")


if __name__ == "__main__":
    raise SystemExit(main())
