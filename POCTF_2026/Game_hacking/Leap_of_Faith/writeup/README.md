# Leap of Faith

## Challenge approach

The prompt says the final platform is intentionally just out of reach and
explicitly permits editing the running game's memory. The delivered files
also included a small team credential bundle, which suggested the game talks
to a server rather than generating the flag entirely offline. I inspected the
Linux executable and found that it is a Godot export with an embedded PCK.

## Recovering the game logic

The separate `FlagToken.gdc` file uses a `GDSC` wrapper and Zstandard data.
Its recovered constants exposed the completion URL and the three headers the
server requires. To understand when those values are acquired and what happens
before completion, I recovered the embedded project with GDRE Tools and
decompiled its GDScript with OpenGDS. All extracted files and tool artifacts
were kept under `~/Downloads/ctf_leap_of_faith`.

The recovered scripts showed this flow:

1. `auth_check.gd` reads `game.token` and `team.key`, requests
   `/api/challenges/47/instance`, and saves the returned nonce.
2. `Ticker.gd` sends a tick every 2.5 seconds. Each tick includes a sequential
   counter and an HMAC-SHA256 over `tick:47:<nonce>:<seq>` using `team.key`.
3. `FlagToken.gd` requests `/api/challenges/47/complete` with the credentials
   and nonce after the goal scene opens.

## Finding and verification

Calling the completion route immediately after obtaining the nonce returned
`insufficient_play_evidence` / `stale_last_tick`. That narrowed the missing
condition to the periodic heartbeat. I implemented the same signed heartbeat
format and interval as the shipped `Ticker.gd`, sent four ticks, then called
the completion route. The server returned a marker successfully.

The reusable solver is [`../solver/solve.py`](../solver/solve.py). Run it with
`python3 ../solver/solve.py`; it reads the provided credentials and prints the
returned flag without displaying either credential.

## Flag

`POCTF{47.930.21cfa30a7f25d79debedb828b9f5d335.7QXBCBC4QK3WYRHMOMIEQEX7KK}`
