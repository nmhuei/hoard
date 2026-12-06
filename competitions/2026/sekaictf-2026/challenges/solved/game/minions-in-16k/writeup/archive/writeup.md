# Minions in 16k — Game (Elo / King-of-the-Hill)

**Flag:** none — this is a **no-flag, ranked Elo / KotH** challenge. Score accrues from in-game
performance (kills) across operator-launched live instances, mapped by the server to a scoreboard
Elo. `meta.yml` `flag` stays empty **by design**; `solved_by: user` (operator-confirmed 2026-06-28).

## Challenge

> Tonight, WE STEAL THE MOON.

- Handout: `game_minions-in-16k.tar.gz` (Rust/Bevy client binaries: `client_linux`, `client.exe`,
  `client_mac`).
- 222 solves, 0 pts shown (Elo-scored, not a flat-point flag challenge).
- Rules (from the prompt): first 10 rounds are **calibration** (1 pt each), after which you are
  assigned an **Elo** that maps to a scoreboard score. **Server stays closed-source.** Instances
  ramp up over the CTF to **4 concurrent**, each lasting **5 minutes**.

So "solving" = build a headless bot that connects to a live instance and plays well enough to
score kills and farm Elo. There is no `SEKAI{}` string anywhere in the binaries (grep-confirmed);
the deliverable is the working bot.

## Approach overview

A real-time competitive arena FPS (Quake-style: quad damage / rocket launcher / mega health /
armor pickups; the "WE STEAL THE MOON" Despicable Me theme). The client renders with Bevy and
talks to the server over QUIC. We never used the Bevy client to play — instead we **reverse-
engineered the wire protocol byte-exact** from `client_linux` and built a **minimal headless QUIC
client** (no rendering) that joins, decodes world state, and drives our player with synthesised
input frames. Then we iterated a play policy against live instances.

Three layers, each ground-truthed against the binary (and later, live traffic), never guessed:

1. **Transport** — QUIC + the matchmaker's UDP-router prefix.
2. **Wire protocol** — client frames (join / input / control) and server frames (roster /
   snapshot / events / reject).
3. **Play policy** — target selection, aim, fire, movement at 64 Hz.

## 1. Transport (QUIC + 16-byte router prefix)

- **QUIC via quinn/rustls.** ALPN is **`minions/0`** (9 bytes), built inline in
  `client::net::dev_client_config` (`malloc(9)` + `movabs "minions/"` `0x2f736e6f696e696d` +
  `movb '0'`). An early phase-1 guess of `minions-in-16k` was wrong — that string is the glTF
  asset *generator*; connecting with it makes the server close with
  `no_application_protocol (0x178)`. With `minions/0` the handshake is accepted.
- **Cert pinning.** `--cert-hash` / `MINIONS_CERTHASH` is a SHA-256 of the DER cert, verified
  post-handshake; `--insecure` / `MINIONS_INSECURE` is a bypass.
- **16-byte UDP-router prefix (byte-exact RE of `client::net::spawn_prefix_shim::{closure}::{closure}`,
  vaddr `0x024a9130`).** Outbound: every UDP datagram is `instance_id[16] || quic_datagram` — the
  shim copies the 16-byte `--instance-id` (closure env `+0x40`) into the send buffer at `+0x1050`,
  memcpy's the QUIC datagram at `+0x1060`, and sends `payload_len + 0x10` bytes (`send`/`sendto`,
  flags `0x4000`). The shim has **exactly one memcpy (the prepend) and no length-shortening on
  inbound** — so the router replies with **plain QUIC**, no inbound strip (live-confirmed: server
  Initials came back as `c9 00000001 …`, unprefixed). Implemented as a `_PrefixSendTransport`
  wrapper around aioquic's datagram transport.

## 2. Wire protocol

Framed by reading `client::net::write_msg::{closure}` and `protocol::decode`, then validated
against captured live traffic.

**Client → server (reliable QUIC stream, LE `u32` length prefix then payload):**

| tag | message | fields |
|---|---|---|
| 0 | Join | `u16 protocol_version (= 11)`, name string, optional `--key` string, deploy/selection byte |
| 1 | Input | `u64 tick`, `u16 buttons` bitfield, two `i32` look angles (fixed-point `look * 65536`, trunc toward 0) |
| 2 | Control | tag-only |

- The `u16` right after the Join tag is the **protocol version** and must be **11**
  (`movw $0xb,0x248(%rbx)` in `client::net::run`); a mismatch yields a stream
  `ServerMessage::Reject` (tag 3, `u32 tag, u64 len, utf8`): *"protocol version mismatch
  (server=11, client=0)"*. (Phase-1 mislabeled this field "variant/skin".)
- **Buttons bitfield:** W/S/A/D = `0x01/0x02/0x04/0x08`, Space(jump) = `0x10`, fire(Mouse1) =
  `0x20`, Ctrl/Shift = `0x40`. Sent at **64 Hz** (`dt = 1/64 = 0.015625`).
- The `--key` maps to a **team name** server-side; the join's display name is that team name
  (here `procrastinators`), which is how we auto-detect our own player id in the roster.

**Server → client:**

| tag | message | channel |
|---|---|---|
| 0 | Roster / scoreboard | stream (periodic) |
| 3 | Reject | stream |
| 6 | Snapshot | reliable stream (length-prefixed) |
| 7 | Events (per-tick: shots, kills) | stream |

- **Snapshot (tag 6):** `u32 tag=6, u32 tick, u32 reserved, u64 entity_count,
  entity_count × 0x26-byte RosterEntry, …events/bools/pickup tail (serde, left raw)`.
- **RosterEntry (0x26 bytes), fixed-point i32 ÷ 65536:**
  ```
  @0x00 u8   id
  @0x01 i32  pos.x   @0x05 i32 pos.y   @0x09 i32 pos.z   (pos = feet; Y-up)
  @0x0d i32  facing.x (sin yaw)   @0x11 i32 facing.z (cos yaw)   (|v| ≈ 1.0)
  @0x15 u32  health  (VALID ONLY FOR THE LOCAL PLAYER — 0 for enemies; anti-cheat)
  @0x19+     per-player flags (a 02 marker + small counter, unmapped)
  ```
- **Pickup/weapon kind enum (byte-exact from the serde variant table):**
  `0 quad_damage · 1 haste · 2 banana · 3 health · 4 flamethrower · 5 shotgun ·
   6 rocket_launcher · 7 armor · 8 mega_health · 9 serum`. Static pickup positions were
  extracted from the arena JSON embedded in `client_linux` (`extract_scenes.py` →
  `arena_pickups.json`).
- **Roster (tag 0):** `u32 tag, u32 count, entries`; each entry's player id is the `u8`
  immediately before its `u64`-length-prefixed UTF-8 name. The end-of-match scoreboard is also a
  tag-0 broadcast carrying monotonic kill/death counters.

## 3. Shared deterministic sim (the facts that decided the bot)

Decompiled `sim::world::World::advance` (the tick the **server** runs) via r2ghidra in the
sandbox; full notes in `solve/attempt-claude-01/re/SIM_SPEC.md`.

- **Score = kills (last-hits), nothing else.** There is no kill/score/damage counter in the
  Player struct; the sim emits a kill only as event type 2 `{killer_id, victim_id}`. So
  leaderboard rank is purely how many enemies you finish. Damage and survival are not scored.
- **Default weapon (mode 0) = HITSCAN**, unlimited ammo, 40 dmg, range 80, ~51-tick refire.
  3 body shots kill 100 HP (1 if quad-boosted). ⇒ aim at the enemy's **current** position; only
  a small latency lead for snapshot staleness (no projectile travel-lead unless holding a
  projectile weapon).
- **Aim convention:** movement-forward = `+(sin yaw, cos yaw)`, but the **fire ray points along
  `-(sin yaw, cos yaw)`** horizontally — i.e. **opposite** the forward vector, both reading the
  same yaw. This single fact was the bot's hardest bug (see below). yaw=0 → +Z; pitch up-positive
  (`forward = (cos·sinYaw, sinPitch, cos·cosYaw)`).
- **Fire = bit `0x20`, edge-detected** (tap → release ≥1 tick → tap); the server gates on the
  refire cooldown. Robust play alternates the bit so a single dropped input doesn't waste a window.
- Player AABB = `pos.xz ± 0.4`, `y ∈ [feet, feet+1.7]`; eye/muzzle = `feet + 1.5`.

## 4. The bug ladder (why it took so many live runs)

Each live instance is a single one-shot ~5-minute window, so iteration was expensive. The bot
went from **0 kills across 5 runs → competitive** only after fixing a chain of conventions that
each *individually* produced a plausible-but-wrong bot:

1. **Backwards MOVE bit** — codec had `0x0001`/`0x0002` (forward/back) swapped. A closed-loop
   `yaw_offset` learner absorbed the resulting π for *navigation*, masking the error — but it
   poisoned aim (next bug).
2. **Never-engage on hidden HP** — enemy `health@0x15` is always 0 on the wire (only the local
   player's HP is filled). The finisher gated targets on `health > 0` and saw every enemy as
   dead. Fix: target by **presence** (`world.enemies()`); presence == alive (dead players drop
   out of the snapshot).
3. **Corner-wedge / flicker-reset** — enemies blink in/out of snapshots; deleting the track each
   time meant the engage threshold never tripped. Fix: persist tracks across a ~1.4 s grace
   window and hunt the nearest visible enemy at any range (only roam pickups when none visible).
4. **Backwards FIRE ray (the real killer)** — decoding tag-7 SHOT events showed our shots pointed
   a **median 156° away** from the enemy. The fire ray is `-(sin yaw, cos yaw)`, so setting
   `yaw = atan2(dx,dz)` to "face" the enemy made movement correct but the gun fire 180° backward.
   Fix: **`yaw = atan2(-dx, -dz)`**. Replaying run-4 telemetry through the fix dropped aim error
   from 156° to a **median 0.0°, 99% within 5°**.

After (4): **first kills** (run #5, 1k/3d), then RTT-compensated lead (v8) → **won a match 9k/1d**.

## 5. Final policy (v9) and the genuine ceiling

Working build: correct MOVE bits · engage by presence · hunt nearest visible enemy with
flicker-persistent tracking · `yaw = atan2(-dx,-dz)` aim · eye-level aim (`AIM_Y = 1.5` → level
shots have `pitch ≈ 0`, robust to pitch-sign) · robust alternating fire · RTT- and
consistency-adaptive lead (full lead for straight-line movers, ~0 lead for jukers) · unpredictable
strafe + hop · anti-stuck veer/jump.

**Outcome:** a solid **mid-pack fragger**, Elo climbed ~150 → ~170 over the fixes. It wins soft
lobbies (9-1, 6-1) and is competitive with mid bots, but is **structurally** out-classed by elite
bots (Infobahn, parkour) that go 0-deaths against the entire field — almost certainly running
**server-side / zero-latency**. Closed-loop hit analysis (`aim_lab.py`, using shot-event endpoints
as ground-truth) measured our hit-rate at **2–3% vs ~25%** against fast erratic targets: we shoot
where they *were* ~RTT ago and they're unpredictable, so we can't lead. The protocol gives **no
per-shot hit feedback** (enemy HP hidden, no hit marker), so further blind tuning is net-flat. The
bot is a competent participant that farms Elo from non-elite lobbies — which is the solve for a
remote-client KotH challenge.

## Why no flag

Grepping all three binaries + extracted strings for `SEKAI`, `flag`, and CTF wrappers found only
handout text and binary noise. Demo mode under `xvfb-run` runs local AI play but prints no
score/flag. The challenge is a live, relative Elo ranking — points come from the bot playing well
over the operator-launched 5-minute instances, exactly as the prompt states. `meta.yml` `flag`
is intentionally empty.

## Reproduce

Live mode needs `aioquic` and an operator-launched instance + matchmaker line
(`--remote/--key/--instance-id/--cert-hash`); one connection per instance slot, full duration
(reconnecting while the slot is held returns `Reject "slot already connected"`).

```
# offline self-tests (no instance needed):
python3 protocol_codec.py self-test
python3 snapshot_world.py self-test
python3 play_policy.py self-test
python3 headless_quic_client.py --self-test
python3 static_verify.py

# live play:
python3 headless_quic_client.py --remote HOST:PORT --key KEY \
    --instance-id ID16HEX --cert-hash SHA256 --team-name procrastinators --play
```

## Artifacts

- `solve/attempt-claude-01/` — the working headless bot: `headless_quic_client.py` (transport +
  shim + loop), `protocol_codec.py` (wire codec), `snapshot_world.py` (world model),
  `play_policy.py` (v9 policy), `aim_lab.py` (offline hit analysis), `static_verify.py`,
  `arena_pickups.json`, and `re/` (decompiled sim: `advance.clean.c`, `SIM_SPEC.md`,
  raycast/hulls dumps).
- `solve/attempt-gpt-01/` — phase-1 RE: scene extraction (`extract_scenes.py`,
  `extracted_scenes/`) and protocol notes.
- `solve/attempt-gpt-05/` — phase-1 codec + transport notes.

## Dead ends

- `SEKAI` / `flag` grep over binaries + strings: nothing but handout text / noise.
- `xvfb-run` demo mode: local AI play, no score/flag printed.
- Offline-only: without the closed-source server, a match key, or a live instance/cert line, the
  recovered frames can't self-verify gameplay score or a flag.
- Chasing leaderboard deltas as a packet-level signal was noise; the operator-reported leaderboard
  score is the only ground truth.
- Pitch-sign and pure aggression "climb" experiments each *cost* real rating — confirming the v3
  pitch convention was right and that closing distance loses against better duelists.
