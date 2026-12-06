# Notes - Pwn Challenge 3

- Service: `VinAI Model Registry v1.0`
- Remote during solving: `nc 172.31.102.101 10134`
- Main bugs:
  - diagnostic prompt: format string bug via unsafe printf usage
  - model name prompt: stack buffer overflow
- Important addresses:
  - `ret`: `0x401204`
  - `win/vault`: `0x4012b6`
  - `/bin/sh` string observed around `0x402054`
  - `/flag.txt` string observed around `0x4020f7`
- Overflow offset to saved RIP: `72`
- Final chain: `A * 72 + ret + win`, then send `cat /flag.txt` to spawned shell.
- Flag: `flag{47960f5f-7718-4c82-8af9-ab7d66622fc7}`

See `../writeup/README.md` and `../solver/solve.py`.

<!-- CTF-SOLVER-RULES:START -->
## CTF solver workflow

- Read `metadata.json` first, then `challenge/NOTE.md`.
- If source provides a service, build its local server or harness in `script/`. If no source exists, do not invent a local server.
- Put every probe, temporary parser, test harness, debug artifact and technical log in `script/`.
- Document analysis and findings in `script/analysis.md`.
- Keep the final reusable solver at `solver/solve.py`.
- Solve and verify locally first; use an instance only after local verification.
- After successful local verification, write `script/worker-report.json` with `{"local_verification":"passed","summary":"what was verified"}`.
- After saving flag to `flag.txt`: Write a thorough, step-by-step cognitive writeup to `writeup/README.md`.
  - Focus strictly on the actual thought process and discovery trail, NOT generic textbook theory:
    1. **Rationale**: Why this exact step was performed.
    2. **Discovery Triggers**: What specific clues, strings, xrefs, code patterns, or anomalies were detected that prompted that action.
    3. **Research Trail**: Exactly what was searched online (queries, docs, CVEs, RFCs, GitHub repositories) and how the findings were applied to this problem.
    4. **Dead-ends & Pivots**: What initial hypotheses failed and why you pivoted to the winning path.
<!-- CTF-SOLVER-RULES:END -->
