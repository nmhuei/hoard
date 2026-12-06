# Writeup: Dadnuvo 2: Grounded

| Property | Value |
| :--- | :--- |
| **Category** | `Car` |
| **Points** | 493 |
| **Author** | - |
| **Solves** | 14 |

## Overview

Dad found the forum posts about getting around Dadnuvo and pushed a patch. You also got moved off the highway and onto the back roads.

This is the sequel to Dadnuvo, on its own server, with its own client.



## Reconnaissance

- Connection: `./car-game-connect chal.tuctf.com:7402`
- Category: `general`
- Triage: [triage.json](../challenge/triage.json)

## Exploitation

Exploit script: [../solver/solve.py](../solver/solve.py)

```bash
python3 ../solver/solve.py
```

## Flag

- Flag: `CTF{...}`