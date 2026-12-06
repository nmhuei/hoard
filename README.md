# ctf-arsenal

Private archive of CTF competitions, solvers, writeups, labs, playbooks, and standalone tools.

| Directory | Contents | Count |
|---|---|---:|
| `competitions/2025/` | 2025 CTF archives (`nns-ctf-2025`) | 1 |
| `competitions/2026/` | 2026 CTF competitions, solvers & writeups | 42 |
| `labs/` | Practice labs (`CyLab_Security_Academy`, `HTB_Lab`, `cryptohack_raw`, `ringzer0`, `Miscellaneous`) | 5 |
| `reference/` | Category playbooks (`ai`, `blockchain`, `crypto`, `forensics`, `game`, `hardware`, `misc`, `osint`, `pwn`, `rev`, `web`) | 11 |
| `tools/` | Standalone scripts & helpers (`proxy.py`, `pow.py`, `coppersmith*`, `ghidra_scripts`, `xxh3_eval.cu`) | 7 |

## Layout

Competitions organize challenges under `<category>/<challenge>/` with `README.md`, `solver/`, and `writeup/` (or `challenges/` for multi-track events). Runtime state, caches, credentials, and heavy dumps are excluded via `.gitignore`.
