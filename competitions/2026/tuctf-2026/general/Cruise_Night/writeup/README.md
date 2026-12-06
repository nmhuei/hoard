# Writeup: Cruise Night

| Property | Value |
| :--- | :--- |
| **Category** | `Car` |
| **Points** | 0 |
| **Author** | - |
| **Solves** | 103 |

## Overview

Need a break? Race other players live on a multiplayer server. Nothing to solve here, and no points. Your flag for showing up is `TUCTF{s4turd4y_n1ght_cru1s1n}`.

Use the `car-game-connect` client from Vice City Circuit's download. Each track has its own server:

| Track | Port |
|---|---|
| Loopback | 7403 |
| Speedbowl | 7404 |
| Dogleg | 7405 |
| Hairpin | 7406 |

`./car-game-connect chal.tuctf.com:<port> --name <your name> --room <room name>`

Friends who use the same room name race together, up to 8 to a room. Leave out `--room` to join any room with space. There are no bots, so bring some friends, or find racing partners in #car-racing on Discord.



## Reconnaissance

- Connection: `./car-game-connect chal.tuctf.com:7403 --room <room name>`
- Category: `general`
- Triage: [triage.json](../challenge/triage.json)

## Exploitation

Exploit script: [../solver/solve.py](../solver/solve.py)

```bash
python3 ../solver/solve.py
```

## Flag

- Flag: `CTF{...}`