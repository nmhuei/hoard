# Writeup: Dadnuvo

| Property | Value |
| :--- | :--- |
| **Category** | `Car` |
| **Points** | 460 |
| **Author** | - |
| **Solves** | 31 |

## Overview

Dad caught you racing at 3am on a school night. He bought this crazy expensive DRM-like parental control tool. Surely theres a way to break it...



## Reconnaissance

- Connection: `./car-game-connect chal.tuctf.com:7401`
- Category: `general`
- Triage: [triage.json](../challenge/triage.json)

## Exploitation

Exploit script: [../solver/solve.py](../solver/solve.py)

```bash
python3 ../solver/solve.py
```

## Flag

- Flag: `CTF{...}`