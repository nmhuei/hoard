# Writeup: The Wheels on the (CAN)Bus

| Property | Value |
| :--- | :--- |
| **Category** | `Car` |
| **Points** | 50 |
| **Author** | - |
| **Solves** | 190 |

## Overview

It seems we have lost connection to the wheels on this car. I know they call talk to each other over a can of some kind, but I don't know much about these new fangled vehicles. Can you take a look?



## Reconnaissance

- Connection: `nc chal.tuctf.com 30004`
- Category: `general`
- Triage: [triage.json](../challenge/triage.json)

## Exploitation

Exploit script: [../solver/solve.py](../solver/solve.py)

```bash
python3 ../solver/solve.py
```

## Flag

- Flag: `CTF{...}`