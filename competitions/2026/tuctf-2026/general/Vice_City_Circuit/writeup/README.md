# Writeup: Vice City Circuit

| Property | Value |
| :--- | :--- |
| **Category** | `Car` |
| **Points** | 487 |
| **Author** | - |
| **Solves** | 18 |

## Overview

Too tired to catch those cars? Struggling to gain **traction** in the race? Don't get road rash trying to beat this fella. Get a _grip_!



## Reconnaissance

- Connection: `./car-game-connect chal.tuctf.com --bus udp`
- Category: `general`
- Triage: [triage.json](../challenge/triage.json)

## Exploitation

Exploit script: [../solver/solve.py](../solver/solve.py)

```bash
python3 ../solver/solve.py
```

## Flag

- Flag: `CTF{...}`