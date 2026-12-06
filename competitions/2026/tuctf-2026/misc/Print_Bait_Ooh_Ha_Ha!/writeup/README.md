# Writeup: Print Bait Ooh Ha Ha!

| Property | Value |
| :--- | :--- |
| **Category** | `Miscellaneous` |
| **Points** | 50 |
| **Author** | - |
| **Solves** | 256 |

## Overview

An employee at a fortune 100 company has been periodically visiting the companies 3D printing lounge the past week. The companies security team was tipped that this individual may be a possible insider threat trying to exfiltrate company secrets to its competitor across the street. We need your help in finding out what this employee was doing on one of the identified printers. 



## Reconnaissance

- Connection: `nc chal.tuctf.com 30003`
- Category: `misc`
- Triage: [triage.json](../challenge/triage.json)

## Exploitation

Exploit script: [../solver/solve.py](../solver/solve.py)

```bash
python3 ../solver/solve.py
```

## Flag

- Flag: `CTF{...}`