# Excavation analysis

The three sample saves and team `save.bin` share the same repeating-XOR save
format. Applying the recovered key `12 3e 67 57 8c fd 4c c4` to `save.bin`
reveals the save header, character data, 16 ordered inventory entries, and
journal text.

The journal clue says the voice is most noticeable in the collected items “in a
particular order” and emphasizes “First things first.” The item names in file
order therefore provide the token: take the first character of each of the 16
inventory entries. This yields `M2YBPSTDXDCSFF4I`.

The official submission endpoint accepted the candidate. The reproducible
extractor is [`../solver/recover_token.py`](../solver/recover_token.py); its
output is recorded in [`verification.md`](verification.md).
