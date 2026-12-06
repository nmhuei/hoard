# Writeup: Capture the Wrapped

| Property | Value |
| :--- | :--- |
| **Category** | `Forensics` |
| **Points** | 50 |
| **Author** | - |
| **Solves** | 244 |

## Overview

Spotify Wrapped 2026 released this week and, while everyone was distracted looking for their "listening twin," it appears they might have missed a hidden CTF flag. Can you find it?



## Reconnaissance

- Connection: `https://capture-the-wrapped.tuctf.com`
- Category: `forensics`
- Triage: [triage.json](../challenge/triage.json)

## Exploitation

Exploit script: [../solver/solve.py](../solver/solve.py)

```bash
python3 ../solver/solve.py
```

## Flag

- Flag: `CTF{...}`