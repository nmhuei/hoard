# Writeup: You Wouldn't Download a Car

| Property | Value |
| :--- | :--- |
| **Category** | `Car` |
| **Points** | 50 |
| **Author** | - |
| **Solves** | 127 |

## Overview

You wouldn't steal a handbag. You wouldn't steal a television. You wouldn't download a car. Don't even try. There is nothing located at 0x00010000. Nothing at all.



## Reconnaissance

- Connection: `nc chal.tuctf.com 30006`
- Category: `general`
- Triage: [triage.json](../challenge/triage.json)

## Exploitation

Exploit script: [../solver/solve.py](../solver/solve.py)

```bash
python3 ../solver/solve.py
```

## Flag

- Flag: `CTF{...}`