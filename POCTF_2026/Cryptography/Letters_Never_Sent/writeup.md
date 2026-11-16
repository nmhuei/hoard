# Letters Never Sent — Writeup

## Flag

```
POCTF{2.930.LPHH6TCZKLR4THVO.MLSHCBBC4D45ZK7EEW56DMCD7U}
```

## Discovery

The image clue revealed the red-starred border labels. Reading clockwise gave:

```
I N F A N T
```

This matched the crib/key candidate `INFANT`.

## Cipher identification

The recovered ciphertext was:

```
TZDHI{2.930.ITGY6HLUYCO4HGYU.BUIGRHMD4X45OJ7EJJ56XBRF7T}
```

Testing the key `INFANT` with the Beaufort cipher produced a valid POCTF flag syntax.

Beaufort equation:

```
C = K - P (mod 26)
P = K - C (mod 26)
```

Only alphabetic characters advance the repeating key; digits and punctuation remain unchanged.

## Reproduction

Run:

```bash
python3 solver.py
```

Output:

```
POCTF{2.930.LPHH6TCZKLR4THVO.MLSHCBBC4D45ZK7EEW56DMCD7U}
```

The official submit endpoint verified the result with `correct=true` for key `INFANT`.
