# Writeup: Dyno Day

| Property | Value |
| :--- | :--- |
| **Category** | `Car` |
| **Points** | 50 |
| **Author** | - |
| **Solves** | 134 |

## Overview

It's dyno day! In order to test the torque and horsepower of our new vehicle, we gotta throw the car on a dyno and get it spinning! But because we take safety _extremely_ seriously, nobody can be in the car to slam the pedal down, especially since the vehicle might **OVERHEAT**.

You've got access to the bus and the canbus specification! Let 'er rip!



## Reconnaissance

- Connection: `nc chal.tuctf.com 30005`
- Category: `general`
- Triage: [triage.json](../challenge/triage.json)

## Exploitation

Exploit script: [../solver/solve.py](../solver/solve.py)

```bash
python3 ../solver/solve.py
```

## Flag

- Flag: `CTF{...}`