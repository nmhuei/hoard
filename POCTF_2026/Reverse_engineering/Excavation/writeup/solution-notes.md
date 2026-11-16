# Excavation — solution notes

The challenge identifies the answer as a 16-character token. Comparing the
three sample saves with the team save reveals a repeating-XOR encoding; using
the recovered 8-byte key decodes the team's save data. The decoded file contains
16 inventory entries and a journal line instructing the reader to follow the
items in the order collected (“First things first”).

Taking the first character of each inventory name, in file order, gives:

```text
M2YBPSTDXDCSFF4I
```

The official `/challenges/excavation/submit` endpoint returned HTTP 200 with
`correct: true` and `Correct.` The token is therefore officially verified.
Run `python3 ../solver/recover_token.py` to reproduce the extraction. The exact
sample/team artifacts and the xortool intermediate are retained under
`challenge/artifacts/` and `script/xortool_out/` respectively.
