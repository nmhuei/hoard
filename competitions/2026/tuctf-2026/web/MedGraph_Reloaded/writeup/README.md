# Writeup: MedGraph: Reloaded

| Property | Value |
| :--- | :--- |
| **Category** | `Web` |
| **Points** | 50 |
| **Author** | - |
| **Solves** | 269 |

## Overview

MedGraph is back! We patched the password leaks and rebuilt our patient portal.
Your records stay yours. At least, that's what the security update says.

Try the demo account: `Demo:TUCTF`.
Find the internal access-verification marker in a confidential patient chart.
No brute forcing or intensive scanning is required.



## Reconnaissance

- Connection: `-`
- Category: `web`
- Triage: [triage.json](../challenge/triage.json)

## Exploitation

Exploit script: [../solver/solve.py](../solver/solve.py)

```bash
python3 ../solver/solve.py
```

## Flag

- Flag: `CTF{...}`