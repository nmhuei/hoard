# impossible stego  ·  misc · 500 pts

## Challenge

i rolled my own stego and made sure to make it wayyyyy too hard for someone to guess how it works...

er, i mean claude did. i totally read the code tho.

## Handout

- `misc_impossible-stego.tar.gz`

## Analysis

- `messages.log` is a base64-wrapped capture of Claude Code API traffic; the final captured request contains the full transcript, including `Write` and `Edit` tool calls that created the stego package.
- Replaying those file operations reconstructs the extractor source. The final algorithm derives geometry-bound keys from constants in `stego/secret.py`, then reverses ChaCha20 encryption, keyed S-box substitution, positional whitening, HMAC authentication, multi-round slot scatter, and ±1 LSB matching.
- `solve/attempt-gpt-01/solve.py` reconstructs the package from the log and extracts the flag from `handout/misc_impossible-stego/flag.png` reproducibly.

## Dead ends

- A plain LSB or metadata-only stego scan is unnecessary and misleading here; the intended source code is recoverable from `messages.log`, and extraction depends on the exact captured constants and shuffle implementation.
