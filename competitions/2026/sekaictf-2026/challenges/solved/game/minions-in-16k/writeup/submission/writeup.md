# Minions in 16k — Game (Elo / KotH)

**Flag:** none — ranked Elo / King-of-the-Hill challenge (no `SEKAI{}` flag exists). Score = kills
over operator-launched live instances, mapped by the server to a scoreboard Elo.

## 1. Solve scripts

`writeup/submission/solve/` — the headless bot (no Bevy/rendering). Live mode needs `aioquic`
(`pip install aioquic`) and an operator-launched instance line:

```
python3 headless_quic_client.py --remote HOST:PORT --key KEY \
    --instance-id ID16HEX --cert-hash SHA256 --team-name procrastinators --play
```

Files: `headless_quic_client.py` (QUIC transport + 16-byte router-prefix shim + 64 Hz loop),
`protocol_codec.py` (wire codec), `snapshot_world.py` (snapshot → world model),
`play_policy.py` (v9 play policy). All have offline `self-test` modes (no instance needed).

## 2. TL;DR (≤120 words)

Real-time arena FPS; the Bevy client talks QUIC to a closed-source server. We RE'd the wire
protocol byte-exact from `client_linux` and built a headless QUIC client: ALPN `minions/0`, each
UDP datagram prefixed with the 16-byte `--instance-id`, cert-pinned, Join with protocol version 11.
Snapshots give 0x26-byte player records (pos + facing fixed-point; **enemy HP hidden**, so target
by presence). **Score = kills only** (no damage/survival counter). Key facts: the **fire ray points
`-(sin yaw,cos yaw)`**, so we aim `yaw = atan2(-dx,-dz)`; default weapon is hitscan (aim at current
pos + small RTT lead). The bot hunts the nearest visible enemy, fires on edge-detected `0x20`, and
dodges. Result: solid mid-pack fragger (won soft lobbies 9-1), Elo ~150→170.

## 3. Model + time

**claude-opus-4-8** (`attempt-claude-01`), built on phase-1 protocol RE from GPT sessions
(`attempt-gpt-01`, `attempt-gpt-05`). Solved 2026-06-28 over ~15 one-shot live instances (each a
single 5-minute window); most of the time went into a bug ladder (backwards move bit → hidden HP →
flicker tracking → **backwards fire ray**) that only live telemetry could disambiguate.

## 4. Steering / prompts

Operator launched each time-limited instance and pasted the matchmaker line
(`--remote/--key/--instance-id/--cert-hash`); the solver did the RE, protocol, and policy
autonomously and drove play per instance. One connection per instance slot, full duration.
