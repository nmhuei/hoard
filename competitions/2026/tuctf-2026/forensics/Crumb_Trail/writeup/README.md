# Writeup: Crumb Trail

| Property | Value |
| :--- | :--- |
| **Category** | `Forensics` |
| **Points** | 50 |
| **Author** | - |
| **Solves** | 131 |

## Overview

We discovered that diagnostic logging had been enabled on an important encryption service. Can the logged information be used to compromise data or are we worrying too much?



## Reconnaissance

- Connection: `-`
- Category: `forensics`
- Triage: [triage.json](../challenge/triage.json)

## Exploitation

Exploit script: [../solver/solve.py](../solver/solve.py)

```bash
python3 ../solver/solve.py
```

## Flag

- Flag: `CTF{...}`