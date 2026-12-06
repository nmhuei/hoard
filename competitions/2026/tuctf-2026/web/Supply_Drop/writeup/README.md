# Writeup: Supply Drop

| Property | Value |
| :--- | :--- |
| **Category** | `Web` |
| **Points** | 50 |
| **Author** | - |
| **Solves** | 105 |

## Overview

Our team mirrors its npm packages on a private registry so builds don't depend on the public internet. Lately one install has been... chatty.

NPM Registry: the connection info below. Nothing here needs the public npm registry.

Heads-up: everything served here is harmless — the "malware" only prints a string. But treat it like the real thing: install in a scratch directory (a container or VM), not somewhere you care about.



## Reconnaissance

- Connection: `https://supply-drop.tuctf.com`
- Category: `web`
- Triage: [triage.json](../challenge/triage.json)

## Exploitation

Exploit script: [../solver/solve.py](../solver/solve.py)

```bash
python3 ../solver/solve.py
```

## Flag

- Flag: `CTF{...}`