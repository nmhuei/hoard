#!/usr/bin/env python3
"""
Play policy for "Minions in 16k" — v4 "ground-truth aim".

Rebuilt on the reverse-engineered shared sim (`sim::world::World::advance`,
see re/SIM_SPEC.md).  The previous versions tuned hand-picked constants against
noisy leaderboard feedback and never climbed.  Two ground-truth facts change
everything:

  1. The codec had FORWARD/BACKWARD swapped (server: 0x0002=forward, 0x0001=back).
     The old yaw_offset learner absorbed the resulting 180 deg, so navigation
     worked but the FIRE RAY (which uses the yaw we send as facing) pointed
     180 deg AWAY from every enemy.  The bot shot backwards => ~0 kills.  Fixed
     in protocol_codec; the convention is now exact (facing = (sin yaw, cos yaw),
     yaw = atan2(dx,dz)), so we aim DIRECTLY with no learned offset.

  2. Leaderboard score == number of KILL events credited to us (last-hits).  Not
     damage, not survival.  So the policy is a FINISHER: face the enemy we can
     most plausibly kill, fire only when the shot will land (slow ~0.8 s refire),
     prioritise low-HP / damage-boosted kills, and don't waste shots.

The default spawn weapon (mode 0) is HITSCAN (instant ray + same-tick damage),
so we aim at the enemy's CURRENT position (plus a small latency lead); only the
mode-3 pickup weapon is a 22 u/s travelling projectile that needs travel-lead.

Pure function of WorldState + config (network lives in headless_quic_client).
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import Optional

import protocol_codec as pc
from snapshot_world import WorldState, Player, Pickup

# --- ground-truth sim constants (re/SIM_SPEC.md) ---------------------------
TICK_RATE = 64
DT = 1.0 / TICK_RATE
PLAYER_HALF_XZ = 0.4          # player AABB horizontal half-extent
PLAYER_HEIGHT = 1.7           # standing AABB: y in [feet, feet+1.7]
EYE_HEIGHT = 1.5              # CONFIRMED: muzzle/eye = feet + 1.5 (.LCPI7_8)
# Aim at our OWN eye height (1.5): for a same-floor enemy dy~=0 => pitch~=0, so the
# shot is a horizontal ray straight into the [feet, feet+1.7] box and does NOT
# depend on the (statically-unproven) pitch SIGN.  v4 aimed feet+0.85, needing a
# downward pitch; if the sign is inverted every level shot sails ~0.65 over the
# head -> 0 kills (exactly what happened).  1.5 is inside the standing box.
AIM_Y = 1.5

# Default weapon = mode 0 (spawn), HITSCAN, unlimited ammo (CONFIRMED from RE):
#   instant ray + same-tick damage, so aim at CURRENT enemy pos (no travel lead).
WPN_DAMAGE = 40              # 3 body shots kill 100 HP; 160 (1 shot) while quad
WPN_COOLDOWN = 51            # ticks between shots (tick+0x33, ~0.8 s @64 Hz)
WPN_RANGE = 80.0            # max hitscan range (.LCPI526_6)
PROJ_SPEED = 22.0            # mode-3 pickup projectile (u/s) — travel-lead only

# Pickup desirability — quad_damage first: 4x dmg => one/two-shot kills (= score).
PICKUP_VALUE = {
    "quad_damage": 120, "serum": 80, "rocket_launcher": 70, "flamethrower": 65,
    "shotgun": 55, "mega_health": 50, "armor": 40, "haste": 45,
    "health": 25, "banana": 15,
}
HEAL_KINDS = {"health", "mega_health", "armor", "serum"}
WEAPON_KINDS = {"quad_damage", "rocket_launcher", "flamethrower", "shotgun"}


@dataclass
class PolicyConfig:
    # --- combat ---
    engage_range: float = 40.0    # start fighting an enemy within this (range 80)
    optimal_range: float = 6.0    # hold close: box subtends a big angle => forgiving
    fire_range: float = 24.0      # only fire up close where shots actually land
    latency_ticks: float = 5.0    # fallback lead (ticks) until live RTT is known
    max_lead: float = 1.0         # cap lead displacement (units); small — big leads
                                  # just miss erratic targets (aim_lab on parkour)
    pitch_sign: float = 1.0       # up-positive (UNPROVEN sign; AIM_Y=eye dodges it)
    track_min_ticks: int = 1      # engage on first sight (seen persists across flicker)
    retreat_hp: int = 20          # only break off to heal below this (death!=score loss)
    dodge_period: int = 9         # ticks between strafe flips (~0.14 s, twitchier)
    # --- roam / pickups ---
    arrive_radius: float = 1.5
    jump_gap_y: float = 1.0
    reach_dy: float = 4.0
    roam_cooldown: int = 360
    # --- anti-stuck ---
    stuck_dist: float = 1.2
    stuck_ticks: int = 28
    escape_ticks: int = 36
    escape_turn: float = 2.2


@dataclass
class _EnemyTrack:
    pos: tuple
    tick: int
    vel: tuple = (0.0, 0.0, 0.0)
    seen: int = 0
    consistency: float = 0.0   # 0=erratic/juking .. 1=straight line (gates lead)


@dataclass
class PolicyState:
    tick: int = 0
    target_pickup: Optional[Pickup] = None
    cur_yaw: float = 0.0
    cur_pitch: float = 0.0
    scan: float = 0.0
    enemy_track: dict = field(default_factory=dict)   # id -> _EnemyTrack
    reached: dict = field(default_factory=dict)        # pickup key -> tick
    anchor_pos: Optional[tuple] = None
    anchor_tick: int = 0
    escape_until: int = 0
    next_fire_ok: int = 0          # earliest tick we may fire again
    fired_last: bool = False        # for edge-detect (release between shots)
    have_quad: int = 0              # tick until which we believe we hold quad (×4)
    rtt: float = 0.0               # live smoothed RTT (s), set by the net loop


def _vlen(v) -> float:
    return math.sqrt(sum(c * c for c in v))


def _sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def _wrap(a: float) -> float:
    return (a + math.pi) % (2 * math.pi) - math.pi


def _pkey(pos) -> tuple:
    return (round(pos[0]), round(pos[1]), round(pos[2]))


def _alive(p: Player) -> bool:
    h = p.raw.get("health")
    return p.active and (h is None or h > 0)


def choose_pickup(world: WorldState, arena: Optional[dict] = None,
                  reach_dy: float = 4.0, exclude: Optional[set] = None,
                  prefer_kinds: Optional[set] = None) -> Optional[Pickup]:
    """Highest-value *reachable* pickup (live snapshot pickups, else static arena)."""
    cands: list[Pickup] = [p for p in world.pickups if p.active and p.pos]
    if not cands and arena:
        for z in arena.get("zones", {}).values():
            for pu in z.get("powerups", []):
                c = pu.get("center")
                if c and len(c) == 3:
                    cands.append(Pickup(kind=pu.get("kind", "?"), pos=tuple(c),
                                        active=True, raw={"static": True}))
    if not cands:
        return None
    me = world.me()
    here = me.pos if me else (0.0, 0.0, 0.0)
    reachable = [p for p in cands if abs(p.pos[1] - here[1]) <= reach_dy]
    if reachable:
        cands = reachable
    if exclude:
        fresh = [p for p in cands if _pkey(p.pos) not in exclude]
        if fresh:
            cands = fresh
    if prefer_kinds:
        pref = [p for p in cands if p.kind in prefer_kinds]
        if pref:
            cands = pref

    def score(p: Pickup) -> float:
        val = PICKUP_VALUE.get(p.kind, 10)
        dist = _vlen(_sub(p.pos, here)) if p.pos else 1e9
        return val - 0.5 * dist

    return max(cands, key=score)


def _update_tracks(world: WorldState, state: PolicyState) -> None:
    """Finite-difference enemy velocities (wire has facing, not velocity).

    NOTE: enemy health is HIDDEN on the wire (the server only fills the health
    field for the local player; enemies always read 0).  Dead players drop out of
    the snapshot, so PRESENCE == alive.  We track/target every present enemy.
    """
    for e in world.enemies():
        prev = state.enemy_track.get(e.id)
        if prev is None:
            state.enemy_track[e.id] = _EnemyTrack(pos=e.pos, tick=state.tick, seen=1)
        else:
            dt = max(1, state.tick - prev.tick)
            raw_v = tuple((e.pos[k] - prev.pos[k]) / (dt * DT) for k in range(3))
            a = 0.5
            vel = tuple(a * raw_v[k] + (1 - a) * prev.vel[k] for k in range(3))
            # consistency = alignment of instantaneous velocity with the smoothed
            # velocity: ~1 for a straight-line mover, ~0 (or negative) for a juker.
            # Gates the aim LEAD so we lead straight movers but aim at a juker's
            # current spot (leading a juker just throws the shot off).
            pl = math.sqrt(sum(c * c for c in prev.vel))
            rl = math.sqrt(sum(c * c for c in raw_v))
            if pl > 0.5 and rl > 0.5:
                cons = sum(raw_v[k] * prev.vel[k] for k in range(3)) / (pl * rl)
            else:
                cons = 0.0
            cons = max(0.0, min(1.0, cons))
            cons = 0.5 * cons + 0.5 * prev.consistency        # smooth
            state.enemy_track[e.id] = _EnemyTrack(pos=e.pos, tick=state.tick,
                                                  vel=vel, seen=prev.seen + 1,
                                                  consistency=cons)
    # age out tracks only after a grace window (survive brief flicker)
    for k in list(state.enemy_track):
        if state.tick - state.enemy_track[k].tick > 90:   # ~1.4 s unseen
            del state.enemy_track[k]


def _pick_target(world: WorldState, state: PolicyState, cfg: PolicyConfig,
                 me: Player) -> Optional[Player]:
    """Pick the nearest currently-visible enemy to HUNT (enemy HP is hidden).

    No range cap: if an enemy is visible at all we move toward it (and fire once
    inside fire_range).  Sitting still roaming pickups while enemies are on the map
    is how we got 0 kills; hunting fixes that.
    """
    best, best_score = None, -1e18
    for e in world.enemies():
        tr = state.enemy_track.get(e.id)
        if tr is None or tr.seen < cfg.track_min_ticks:
            continue
        d = _vlen(_sub(e.pos, me.pos))
        if d > cfg.engage_range:
            continue
        spd = _vlen(tr.vel)
        # HITTABILITY: prefer close + slow + predictable (consistent) enemies. In a
        # mixed lobby this farms kills off beatable bots instead of wasting the fight
        # on a fast juker (e.g. parkour) we'll miss anyway.
        score = (cfg.engage_range - d) * 1.5      # closer = easier
        score += tr.consistency * 12.0            # predictable = hittable
        score -= spd * 2.5                         # fast = hard to hit
        if score > best_score:
            best, best_score = e, score
    return best


def decide(world: WorldState, state: PolicyState, cfg: PolicyConfig = PolicyConfig(),
           arena: Optional[dict] = None) -> bytes:
    """Return one encoded Input frame (payload) for this tick."""
    state.tick += 1
    me = world.me()
    buttons = 0
    want_fire = False
    desired = None          # world heading to FACE (radians, atan2(dx,dz))
    want_pitch = 0.0

    if me is not None:
        _update_tracks(world, state)

    my_hp = me.raw.get("health") if me else None
    target = None
    if me is not None and (my_hp is None or my_hp >= cfg.retreat_hp):
        target = _pick_target(world, state, cfg, me)

    if me is not None and target is not None:
        tr = state.enemy_track[target.id]
        eye = (me.pos[0], me.pos[1] + EYE_HEIGHT, me.pos[2])
        dist0 = _vlen(_sub(target.pos, me.pos))
        # hitscan: the snapshot is stale by ~RTT, and our input takes ~RTT/2 more to
        # apply, so aim where the enemy WILL be at resolution time.  Lead by the live
        # smoothed RTT (round trip ~ snapshot age + input delay), with a fallback.
        lead_t = state.rtt if state.rtt > 1e-3 else cfg.latency_ticks * DT
        # offline hit-sim (aim_lab) on real parkour recordings: ANY lead lowers hit
        # rate vs an erratic target — aiming at the most-recent position wins.  So
        # gate lead by consistency SQUARED: full lead only for a clearly straight-line
        # mover, ~0 for anything that jukes at all.
        lead_t *= tr.consistency * tr.consistency
        lead = [tr.vel[k] * lead_t for k in range(3)]
        lmag = math.sqrt(sum(c * c for c in lead))
        if lmag > cfg.max_lead:
            lead = [c * cfg.max_lead / lmag for c in lead]
        aim = (target.pos[0] + lead[0],
               target.pos[1] + AIM_Y + lead[1],
               target.pos[2] + lead[2])
        d = _sub(aim, eye)
        horiz = math.hypot(d[0], d[2])
        # AIM CONVENTION (verified from live shot events, run #4): the fire ray
        # points along -(sin yaw, cos yaw) horizontally (OPPOSITE the movement
        # forward). So to put the gun on a target at world bearing (d.x,d.z) we send
        # yaw = atan2(-d.x, -d.z).  (v4-v6 sent atan2(+d.x,+d.z) => every shot flew
        # ~180 deg away from the enemy => 0 kills across 3 runs.)
        desired = math.atan2(-d[0], -d[2])
        want_pitch = cfg.pitch_sign * (math.atan2(d[1], horiz) if horiz > 1e-6 else 0.0)

        # fire: while a target is in close range, ALTERNATE the fire bit every tick.
        # firing is edge-detected server-side and gated by its own cooldown.
        dist = math.sqrt(horiz * horiz + d[1] * d[1])
        if dist <= cfg.fire_range:
            want_fire = (state.tick % 2 == 0)

        # movement: with the negated aim-yaw, the movement basis flips too, so
        # BACKWARD moves TOWARD the target and FORWARD moves away.  Strafe (L/R) is
        # symmetric => still fine for dodging.
        if dist0 > cfg.optimal_range:
            buttons |= pc.BTN_BACKWARD            # approach
        elif dist0 < cfg.optimal_range * 0.6:
            buttons |= pc.BTN_FORWARD             # back off
        # UNPREDICTABLE strafe: a periodic flip is easy for a good bot to lead, so
        # vary the dodge interval pseudo-randomly (deterministic hash of tick).
        seg = state.tick // cfg.dodge_period
        if ((seg * 2654435761) >> 5) & 1:
            buttons |= pc.BTN_LEFT
        else:
            buttons |= pc.BTN_RIGHT
        if ((state.tick * 40503) >> 4) % 7 == 0:   # irregular hop
            buttons |= pc.BTN_JUMP

    elif me is not None:
        # roam: prefer quad_damage (4x dmg, KEEPS our reliable hitscan => 1-shot
        # kills) over weapon-swap pickups (which can switch us to harder-to-aim
        # projectile modes); grab heals when hurt.
        recent = {k for k, t in state.reached.items() if state.tick - t < cfg.roam_cooldown}
        prefer = HEAL_KINDS if (my_hp is not None and my_hp < cfg.retreat_hp) else {"quad_damage"}
        tgt = choose_pickup(world, arena, cfg.reach_dy, exclude=recent, prefer_kinds=prefer)
        state.target_pickup = tgt
        if tgt and tgt.pos:
            to = _sub(tgt.pos, me.pos)
            if _vlen(to) > cfg.arrive_radius:
                desired = math.atan2(to[0], to[2])
                buttons |= pc.BTN_FORWARD
                if to[1] > cfg.jump_gap_y:
                    buttons |= pc.BTN_JUMP
            else:
                state.reached[_pkey(tgt.pos)] = state.tick
                if tgt.kind == "quad_damage":
                    state.have_quad = state.tick + int(20 * TICK_RATE)  # ~20 s belief

    # --- yaw to send (exact convention: facing = (sin yaw, cos yaw)) -----------
    if desired is None:
        send_yaw = state.cur_yaw
        if me is not None:                        # no target: gentle search sweep
            state.scan = _wrap(state.scan + 0.18)
            send_yaw = state.scan
            buttons |= pc.BTN_FORWARD
    else:
        send_yaw = desired

    # --- anti-stuck: veer + jump if we intend to move but aren't progressing ----
    moving_intent = bool(buttons & (pc.BTN_FORWARD | pc.BTN_BACKWARD | pc.BTN_LEFT | pc.BTN_RIGHT))
    if me is not None and moving_intent:
        if state.anchor_pos is None:
            state.anchor_pos, state.anchor_tick = me.pos, state.tick
        elif _vlen(_sub(me.pos, state.anchor_pos)) > cfg.stuck_dist:
            state.anchor_pos, state.anchor_tick = me.pos, state.tick
        elif state.tick - state.anchor_tick > cfg.stuck_ticks and state.tick >= state.escape_until:
            state.escape_until = state.tick + cfg.escape_ticks
            state.anchor_pos, state.anchor_tick = me.pos, state.tick
            # if we wedged chasing a pickup, blacklist it so we stop running into
            # the wall and go somewhere else (fixes the corner-fixation lock).
            if target is None and state.target_pickup and state.target_pickup.pos:
                state.reached[_pkey(state.target_pickup.pos)] = state.tick
    if state.tick < state.escape_until:
        send_yaw = _wrap(send_yaw + cfg.escape_turn)
        buttons |= pc.BTN_FORWARD | pc.BTN_JUMP

    state.cur_yaw = send_yaw
    state.cur_pitch = want_pitch

    # --- fire ------------------------------------------------------------------
    # want_fire already alternates per tick (even ticks) while a target is in
    # range, giving the server a rising edge every 2 ticks; its own cooldown gates
    # the real rate.  Never fire while escaping (send_yaw is veered off-target).
    if state.tick < state.escape_until:
        want_fire = False
    if want_fire:
        buttons |= pc.BTN_PRIMARY

    return pc.encode_input(state.tick, buttons, yaw=send_yaw, pitch=want_pitch)


def _self_test() -> None:
    import struct
    from snapshot_world import parse_world

    def mkrec(pid, pos, hp=100):
        b = bytearray(0x26)
        b[0x00] = pid
        struct.pack_into("<iii", b, 0x01, *(round(c * 65536) for c in pos))
        struct.pack_into("<I", b, 0x15, hp)
        return bytes(b)

    # The FIRE RAY = -(sin yaw, cos yaw) horizontally (verified live).  Check the
    # ray actually points AT the enemy (that's what matters, not the raw yaw).
    def fire_dir(yaw):
        return (-math.sin(yaw), -math.cos(yaw))   # horizontal fire direction

    # Enemy straight ahead (+Z, +10): fire ray should point +Z; should fire.
    recs = mkrec(1, (0.0, 0.0, 0.0)) + mkrec(2, (0.0, 0.0, 10.0))
    payload = struct.pack("<IIIQ", pc.TAG_SNAPSHOT, 1, 0, 2) + recs + struct.pack("<QQ", 0, 0)
    st = PolicyState()
    fire_seen = aim_ok = False
    for t in range(6):
        ws = parse_world(payload, me_id=1)
        tag, tick, buttons, yawf, pitchf = struct.unpack("<IQHii", decide(ws, st))
        fx, fz = fire_dir(yawf / 65536.0)
        if fz > 0.99 and abs(fx) < 0.05:        # ray points +Z = at the enemy
            aim_ok = True
        if buttons & pc.BTN_PRIMARY:
            fire_seen = True
    assert aim_ok, "fire ray must point +Z at the enemy"
    assert fire_seen, "should fire at a close, tracked, in-range enemy"

    # +X enemy: fire ray should point +X.
    recs = mkrec(1, (0.0, 0.0, 0.0)) + mkrec(2, (10.0, 0.0, 0.0))
    payload = struct.pack("<IIIQ", pc.TAG_SNAPSHOT, 1, 0, 2) + recs + struct.pack("<QQ", 0, 0)
    st = PolicyState()
    fx = fz = 0.0
    for t in range(4):
        ws = parse_world(payload, me_id=1)
        _, _, _, yawf, _ = struct.unpack("<IQHii", decide(ws, st))
        fx, fz = fire_dir(yawf / 65536.0)
    assert fx > 0.99 and abs(fz) < 0.05, f"+X enemy => fire ray +X, got ({fx:.2f},{fz:.2f})"

    # Roam fallback: no enemies, static arena -> move toward a pickup.
    import json, os
    arena = json.load(open(os.path.join(os.path.dirname(__file__), "arena_pickups.json")))
    recs = mkrec(1, (0.0, 0.0, 0.0))
    payload = struct.pack("<IIIQ", pc.TAG_SNAPSHOT, 2, 0, 1) + recs + struct.pack("<QQ", 0, 0)
    st = PolicyState()
    frame = decide(parse_world(payload, me_id=1), st, arena=arena)
    _, _, buttons, _, _ = struct.unpack("<IQHii", frame)
    assert buttons & pc.BTN_FORWARD, "should advance toward a pickup while roaming"

    print("self-test ok")


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "self-test":
        _self_test()
    else:
        print("usage: play_policy.py self-test")
