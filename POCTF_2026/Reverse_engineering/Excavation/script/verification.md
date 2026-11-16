# Verification — Excavation

- Candidate: `M2YBPSTDXDCSFF4I` (16-character token, as specified by the challenge).
- Local derivation: XOR-decoding `save.bin` with the recovered 8-byte key exposes
  the ordered inventory and journal clue. Taking the first character of each of
  the 16 inventory entries reproduces the candidate.
- Reproducible check: `python3 ../solver/recover_token.py` prints the same token.
- Official verification: authenticated `POST /challenges/excavation/submit`
  returned HTTP 200 with `{"correct":true,"message":"Correct."}`.
- Status: VERIFIED; the official platform accepted the answer.
- Authentication cookies are not stored in this workspace.
