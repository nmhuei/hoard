# Writeup: Snow Day

| Property | Value |
| :--- | :--- |
| **Category** | `Misc` |
| **Points** | 413 |
| **Author** | - |
| **Solves** | 45 |

## Overview

It's 2:40 AM, Tulsa has nine inches of snow, and County General needs a clear road for the ambulances before dawn. You drive a plow out of the city yard, and dispatch says fuel is tight tonight.

The controls are live, so connect with your terminal in raw mode: `socat -,raw,echo=0 tcp:chal.tuctf.com:30009` (or `stty raw -echo; nc chal.tuctf.com 30009; stty sane`), using the port below. You'll need an 80x24 terminal.



## Reconnaissance

- Connection: `nc chal.tuctf.com 30009`
- Category: `misc`
- Triage: [triage.json](../challenge/triage.json)

## Exploitation

Exploit script: [../solver/solve.py](../solver/solve.py)

```bash
python3 ../solver/solve.py
```

## Flag

- Flag: `CTF{...}`