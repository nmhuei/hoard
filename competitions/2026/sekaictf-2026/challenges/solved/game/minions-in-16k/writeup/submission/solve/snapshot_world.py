#!/usr/bin/env python3
"""
Snapshot -> WorldState layer for "Minions in 16k" (task 2).

`protocol_codec.decode_snapshot_prefix` recovers the *structural* tag-6 Snapshot:
header + three manual collections + a serde tail.  This module names that into a
play-usable WorldState (my player, other players, pickups) and ships an
OFFLINE CALIBRATION step that locks the still-unconfirmed field offsets the first
time we see one real Snapshot.

What is byte-exact-confirmed from the binary (client_linux):
  * Snapshot = "struct Snapshot with 5 elements".
  * Player roster element = "struct RosterEntry with 7 elements"; named fields
    seen in .rodata: id, pos, dir, active (+3 more: very likely health, armor,
    weapon/score).
  * Pickup/weapon kind enum, index 0..9 (protocol_codec.PICKUP_KINDS), order is
    the wire discriminant order.
  * Manual prefix layout (protocol_codec.decode_snapshot_prefix):
      u32 tag=6, u32 tick, u32 reserved,
      u64 n; n x 0x26-byte record      (the roster / entity records)
      u64 m; m x 0x1a-byte record      (events / vec2-like records)
      u64 k; k x u8(<2)                (per-entity bool flags)
      ... serde tail (pickup states) ...

What still needs ONE live Snapshot to lock (honest gap):
  * Exact byte offsets of pos[3]/dir[2] inside the 0x26 record, and whether they
    are f32 or i32 fixed-point.  `calibrate_record_layout()` solves this
    automatically from a single captured Snapshot by brute-forcing candidate
    float triples and scoring them against the arena AABB (floor_y..ceiling_y and
    per-zone bounds), so no guessing is committed to code.

Nothing here contacts the network.
"""
from __future__ import annotations

import json
import math
import os
import struct
from dataclasses import dataclass, field
from typing import Any, Optional

import protocol_codec as pc

ENTITY_RECORD_LEN = 0x26  # 38 bytes
EVENT_RECORD_LEN = 0x1A   # 26 bytes


@dataclass
class Player:
    id: int
    pos: tuple[float, float, float]
    dir: tuple[float, float]            # (yaw, pitch) radians, best-effort
    active: bool
    raw: dict[str, Any] = field(default_factory=dict)


@dataclass
class Pickup:
    kind: str
    pos: Optional[tuple[float, float, float]]
    active: bool
    raw: dict[str, Any] = field(default_factory=dict)


@dataclass
class WorldState:
    tick: int
    me_id: Optional[int]
    players: list[Player]
    pickups: list[Pickup]
    raw: dict[str, Any] = field(default_factory=dict)

    def me(self) -> Optional[Player]:
        for p in self.players:
            if p.id == self.me_id:
                return p
        return None

    def enemies(self) -> list[Player]:
        return [p for p in self.players if p.active and p.id != self.me_id]


# ---------------------------------------------------------------------------
# RosterEntry (0x26-byte) layout — CONFIRMED from live Snapshots (attempt-claude-01):
#   @0x00 u8   id            (matches roster ids 0..N)
#   @0x01 i32  pos.x  (fixed-point /65536)
#   @0x05 i32  pos.y  (fixed-point /65536)
#   @0x09 i32  pos.z  (fixed-point /65536)
#   @0x0d i32  dir.x  (fixed; unit-ish facing vector, e.g. (-0.59,-0.83))
#   @0x11 i32  dir.z  (fixed)
#   @0x15 u32  health/state (100 = full; 0 = dead/respawning)
# e.g. id=2 -> pos (2.53,16.30,-2.66) dir (-0.59,-0.83) = a player up in the hall.
# ---------------------------------------------------------------------------
@dataclass
class RecordLayout:
    """Where the fields live inside a 0x26-byte RosterEntry record."""
    id_off: int = 0x00
    id_is_u32: bool = False     # id is a u8
    pos_off: int = 0x01
    dir_off: int = 0x0D
    health_off: int = 0x15
    fixed_point: bool = True    # i32 * 1/65536
    confirmed: bool = True

    def read_id(self, rec: bytes) -> int:
        if self.id_is_u32:
            return struct.unpack_from("<I", rec, self.id_off)[0]
        return rec[self.id_off]

    def _f(self, rec: bytes, off: int) -> float:
        if self.fixed_point:
            return struct.unpack_from("<i", rec, off)[0] / 65536.0
        return struct.unpack_from("<f", rec, off)[0]

    def read_pos(self, rec: bytes) -> tuple[float, float, float]:
        o = self.pos_off
        return (self._f(rec, o), self._f(rec, o + 4), self._f(rec, o + 8))

    def read_dir(self, rec: bytes) -> tuple[float, float]:
        o = self.dir_off
        return (self._f(rec, o), self._f(rec, o + 4))

    def read_health(self, rec: bytes) -> Optional[int]:
        # @0x15 is health (100=full) but reads transition garbage during
        # death/respawn; treat out-of-range as unknown (None).
        h = struct.unpack_from("<I", rec, self.health_off)[0]
        return h if 0 <= h <= 200 else None

    def read_active(self, rec: bytes) -> bool:
        # Present in the snapshot => active; health>0 distinguishes alive vs dead.
        return True


DEFAULT_LAYOUT = RecordLayout()


def _entity_records(decoded: dict[str, Any], payload: bytes) -> list[bytes]:
    """Re-slice raw 0x26-byte records from a decoded snapshot prefix.

    decode_snapshot_prefix gives field-split dicts; for layout work we want the
    raw bytes, so we recompute the record region from the payload using the same
    cursor math.
    """
    c = pc.Cursor(payload)
    assert c.read_u32() == pc.TAG_SNAPSHOT
    c.read_u32()  # tick
    c.read_u32()  # reserved
    n = c.read_u64()
    start = c.off
    recs = [payload[start + i * ENTITY_RECORD_LEN: start + (i + 1) * ENTITY_RECORD_LEN]
            for i in range(n)]
    return recs


def parse_roster(payload: bytes) -> dict[int, str]:
    """Parse a tag-0 roster message -> {player_id: name}.

    Confirmed live: names are u64-length-prefixed UTF-8; the player id is the
    single byte immediately preceding the length. (Display name == the team name
    the server maps from your --key, e.g. "procrastinators".)
    """
    out: dict[int, str] = {}
    n = len(payload)
    j = 8  # skip u32 tag + u32 count
    while j < n - 8:
        ln = int.from_bytes(payload[j:j + 8], "little")
        if 1 <= ln <= 64 and j + 8 + ln <= n:
            cand = payload[j + 8:j + 8 + ln]
            if all(32 <= c < 127 for c in cand) and any(chr(c).isalnum() for c in cand):
                pid = payload[j - 1]
                out[pid] = cand.decode("utf-8", "replace")
                j = j + 8 + ln
                continue
        j += 1
    return out


def parse_world(payload: bytes, *, layout: RecordLayout = DEFAULT_LAYOUT,
                me_id: Optional[int] = None, strict: bool = False) -> WorldState:
    """Decode a tag-6 Snapshot payload into a WorldState using `layout`."""
    decoded = pc.decode_snapshot_prefix(payload, strict=strict)
    recs = _entity_records(decoded, payload)
    players: list[Player] = []
    for rec in recs:
        if len(rec) < ENTITY_RECORD_LEN:
            continue
        try:
            players.append(Player(
                id=layout.read_id(rec),
                pos=layout.read_pos(rec),
                dir=layout.read_dir(rec),
                active=layout.read_active(rec),
                raw={"hex": rec.hex(), "health": layout.read_health(rec)},
            ))
        except struct.error:
            continue
    # Pickups live in the serde tail; until the tail layout is locked live we
    # surface it raw and let the caller fold in static arena_pickups.json.
    pickups: list[Pickup] = []
    return WorldState(
        tick=decoded["snapshot_tick_u32_04"],
        me_id=me_id,
        players=players,
        pickups=pickups,
        raw={"tail_hex": decoded.get("tail_raw_hex", ""),
             "event_count": decoded.get("event_count"),
             "bool_count": decoded.get("bool_count")},
    )


# ---------------------------------------------------------------------------
# Calibration: lock pos/dir offsets from ONE real snapshot, no guessing.
# ---------------------------------------------------------------------------
def _arena_bounds(arena_path: str) -> tuple[float, float, float]:
    """Return (floor_y, ceiling_y, max_abs_xz) from arena_pickups.json."""
    d = json.load(open(arena_path))
    man = d.get("manifest", {})
    floor_y = float(man.get("floor_y", 0.0))
    ceil_y = float(man.get("ceiling_y", 20.0))
    max_xz = 1.0
    for z in d.get("zones", {}).values():
        for pu in z.get("powerups", []):
            c = pu.get("center") or []
            if len(c) == 3:
                max_xz = max(max_xz, abs(c[0]), abs(c[2]))
    return floor_y, ceil_y, max_xz * 1.5 + 5.0  # generous arena radius


def calibrate_record_layout(snapshot_payload: bytes, arena_path: str,
                            *, verbose: bool = False) -> Optional[RecordLayout]:
    """Brute-force the pos/dir float offsets from one captured Snapshot.

    For every candidate (mode in {f32, fixed-point}, pos_off in 0..0x26-12) we
    decode all roster records' 3-float triple and score it: a triple is
    "arena-plausible" if x,z are within +-max_xz and y in
    [floor_y-2, ceiling_y+2].  The offset that makes the most records plausible
    (and non-degenerate) wins.  Returns a confirmed RecordLayout or None.
    """
    floor_y, ceil_y, max_xz = _arena_bounds(arena_path)
    recs = _entity_records(pc.decode_snapshot_prefix(snapshot_payload, strict=False),
                           snapshot_payload)
    recs = [r for r in recs if len(r) == ENTITY_RECORD_LEN]
    if not recs:
        return None

    def plausible(x: float, y: float, z: float) -> bool:
        for v in (x, y, z):
            if math.isnan(v) or math.isinf(v):
                return False
            # Reject f32 denormals: these are what you get when an integer field
            # (id, flags) is mis-read as a float, so they must not score.
            if 0.0 < abs(v) < 1e-20:
                return False
        if abs(x) > max_xz or abs(z) > max_xz:
            return False
        if not (floor_y - 2.0 <= y <= ceil_y + 2.0):
            return False
        if x == 0.0 and y == 0.0 and z == 0.0:
            return False  # degenerate / uninitialised
        # A real coordinate triple has at least one clearly non-trivial component.
        if max(abs(x), abs(y), abs(z)) < 0.01:
            return False
        return True

    best = None  # (score, mode_fixed, off)
    for fixed in (False, True):
        for off in range(0, ENTITY_RECORD_LEN - 12 + 1):
            score = 0
            for r in recs:
                try:
                    if fixed:
                        xs = [struct.unpack_from("<i", r, off + 4 * k)[0] / 65536.0
                              for k in range(3)]
                    else:
                        xs = [struct.unpack_from("<f", r, off + 4 * k)[0]
                              for k in range(3)]
                except struct.error:
                    continue
                if plausible(*xs):
                    score += 1
            if best is None or score > best[0]:
                best = (score, fixed, off)
            if verbose:
                print(f"  mode={'fixed' if fixed else 'f32'} pos_off={off:#04x} score={score}/{len(recs)}")

    if not best or best[0] == 0:
        return None
    score, fixed, off = best
    lay = RecordLayout(pos_off=off, dir_off=off + 12, fixed_point=fixed, confirmed=True)
    if verbose:
        print(f"[calibrate] best pos_off={off:#04x} mode={'fixed' if fixed else 'f32'} "
              f"plausible={score}/{len(recs)}")
    return lay


def load_arena(arena_path: str) -> dict[str, Any]:
    return json.load(open(arena_path))


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser(description="Snapshot -> WorldState / layout calibration")
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("self-test")
    p = sub.add_parser("calibrate", help="lock record layout from one captured snapshot")
    p.add_argument("snapshot_hex")
    p.add_argument("--arena", default=os.path.join(os.path.dirname(__file__), "arena_pickups.json"))
    p.add_argument("-v", "--verbose", action="store_true")
    args = ap.parse_args()

    if args.cmd == "self-test":
        # Build records in the CONFIRMED wire layout (id u8@0, i32-fixed pos
        # @1/5/9, dir @0x0d/0x11, health u32@0x15) and check parse + roster.
        def mkrec(pid, pos, d=(0.0, 0.0), health=100):
            b = bytearray(ENTITY_RECORD_LEN)
            b[0x00] = pid
            struct.pack_into("<iii", b, 0x01, *(round(c * 65536) for c in pos))
            struct.pack_into("<ii", b, 0x0D, *(round(c * 65536) for c in d))
            struct.pack_into("<I", b, 0x15, health)
            return bytes(b)
        recs = mkrec(3, (-26.0, 0.0, -14.0)) + mkrec(2, (2.53, 16.30, -2.66), (-0.59, -0.83))
        payload = struct.pack("<IIIQ", pc.TAG_SNAPSHOT, 7, 0, 2) + recs + struct.pack("<QQ", 0, 0)
        ws = parse_world(payload, me_id=3)
        assert ws.tick == 7 and len(ws.players) == 2, ws
        assert ws.me().id == 3 and abs(ws.me().pos[0] + 26.0) < 1e-2, ws.me()
        assert abs(ws.players[1].pos[1] - 16.30) < 1e-2 and ws.me().raw["health"] == 100
        # roster parse: id is the byte before each u64-len-prefixed name
        def mkentry(pid, name):
            nb = name.encode()
            return bytes([pid]) + struct.pack("<Q", len(nb)) + nb
        roster_payload = struct.pack("<II", 0, 2) + mkentry(0, "299") + mkentry(3, "procrastinators")
        r = parse_roster(roster_payload)
        assert r.get(3) == "procrastinators" and r.get(0) == "299", r
        print("self-test ok")
    elif args.cmd == "calibrate":
        payload = bytes.fromhex(args.snapshot_hex.replace("0x", "").strip())
        lay = calibrate_record_layout(payload, args.arena, verbose=args.verbose)
        if lay is None:
            print("calibration failed: no arena-plausible float offset found")
            raise SystemExit(1)
        print(json.dumps(lay.__dict__, indent=2))
