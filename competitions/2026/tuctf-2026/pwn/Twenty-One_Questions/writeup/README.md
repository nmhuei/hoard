# Writeup: Twenty-One Questions

| Property | Value |
| :--- | :--- |
| **Category** | `Pwn` |
| **Points** | 50 |
| **Author** | - |
| **Solves** | 184 |

## Overview

A hacking group has infected our servers with ransomware that encrypted all of our important files. However, there
appears to be a game of 21 questions attached that we believe can be used to find the key to unencrypt our servers. 
Can you find the flag that we need?



## Reconnaissance

- Connection: `nc chal.tuctf.com 30007`
- Category: `pwn`
- Triage: [triage.json](../challenge/triage.json)

## Exploitation

Exploit script: [../solver/solve.py](../solver/solve.py)

```bash
python3 ../solver/solve.py
```

## Flag

- Flag: `CTF{...}`