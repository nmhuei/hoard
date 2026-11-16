# Leap of Faith analysis

## Discovery trail

1. The challenge description says the last platform requires an impossible
   jump, and includes `game.token` plus `team.key` for the exported Godot game.
   The Linux export is an ELF binary with an embedded Godot PCK.
2. `FlagToken.gdc` starts with `GDSC` and a Zstandard frame. Decompressing it
   exposed the game-completion route and the required game-token, team-key, and
   challenge-nonce headers.
3. The PCK contains `auth_check.gdc`, `FlagToken.gdc`, `Ticker.gdc`, and
   `player.gdc`. I recovered the scripts in a temporary Downloads workspace
   with GDRE Tools and decompiled the GDScript with OpenGDS.
4. `auth_check.gd` obtains a nonce from `/api/challenges/47/instance`.
   `Ticker.gd` posts every 2.5 seconds to `/api/challenges/47/tick` with
   `HMAC-SHA256(team.key, "tick:47:<nonce>:<seq>")` in the JSON body.
   `FlagToken.gd` posts `{}` to `/api/challenges/47/complete` after reaching
   the goal, carrying the same credentials and nonce headers.
5. A direct completion request returned `insufficient_play_evidence` with
   detail `stale_last_tick`. Four sequential signed heartbeats at the game's
   configured interval refreshed the evidence; the completion endpoint then
   returned the flag marker.

## Reproduction

From this challenge directory, run:

```bash
python3 solver/solve.py
```

The solver reads the provided credentials, requests a nonce, sends four
heartbeats matching the game's HMAC protocol, then calls the completion route.
It does not print either credential.

## Research/tools

- [OpenGDS](https://github.com/ABDO10DZ/OpenGDS) decompiled the supplied
  Godot 4.7.1 bytecode after the script's GDSC v101 wrapper was recognized.
- [GDRE Tools](https://github.com/GDRETools/gdsdecomp) recovered the embedded
  PCK and project scripts from the Linux export.

## Flag

`POCTF{47.930.21cfa30a7f25d79debedb828b9f5d335.7QXBCBC4QK3WYRHMOMIEQEX7KK}`
