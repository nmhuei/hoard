# Writeup: TierList

| Property | Value |
| :--- | :--- |
| **Category** | `web` |
| **Points** | 150 |
| **Author** | - |
| **Solves** | 15 |

## Overview

Web app: http://127.0.0.1:36409/
Admin bot (send URL via TCP): nc 127.0.0.1 34901
The admin bot sets the flag cookie (`x3c{...}`) on http://127.0.0.1:36409/ and visits your URL.


## Reconnaissance

- Connection: `nc 127.0.0.1 34901`
- Category: `web`
- Triage: [triage.json](../challenge/triage.json)

## Exploitation

Exploit script: [../solver/solve.py](../solver/solve.py)

```bash
python3 ../solver/solve.py
```

## Flag

- Flag: `CTF{...}`