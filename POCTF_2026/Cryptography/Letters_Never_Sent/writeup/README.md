# Letters Never Sent — Verified Writeup

## Solution

The image clue revealed that the red-starred border labels read clockwise:

```
INFANT
```

This was used as the Beaufort cipher key.

Given ciphertext:

```
TZDHI{2.930.ITGY6HLUYCO4HGYU.BUIGRHMD4X45OJ7EJJ56XBRF7T}
```

Beaufort uses:

```
P = K - C (mod 26)
```

Applying the repeating key `INFANT` only to alphabetic characters produces:

```
POCTF{2.930.LPHH6TCZKLR4THVO.MLSHCBBC4D45ZK7EEW56DMCD7U}
```

The official submit response verified the flag as correct.
