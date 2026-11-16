# The Apparatus, Rapport — analysis

## Evidence

- Refreshed the authenticated challenge page at `https://pointeroverflowctf.com/challenges/rapport/` (HTTP 200).
- Preserved the personalized board and both ciphertexts in `challenge/instance.html` and `challenge/instance.txt`.
- Ran `python3 solver/solve.py`; it independently enumerated legal move orders and reproduced both plaintexts below.

## Board and move order

The final board has X at `C,G,H,I`, O at `A,D,F`, and `B,E` empty. The legal move order `G F C A H D I` places X/O alternately. X has no winning line after moves 1, 3, or 5; move 7 places X at I and completes `GHI`.

The seven labels form the key `GFCAHDI`. Map `A..I` to shifts `0..8`. Decrypt each ciphertext byte in printable ASCII with:

```text
plain[i] = chr(((ord(cipher[i]) - 32 - shift(key[i mod 7])) mod 95) + 32)
```

## Reproduced plaintext

Primary:

```text
POCTF{5.930.SCX5I66JMKJHYET3.O7FR26PDI36GMRGXKWCWV7DZ4V}
```

Secondary:

```text
By salt and by ash, by the breath drawn but not returned, we open the way.
```

The primary matches the challenge flag format and the secondary decrypts to coherent English using the same key. The candidate is stored locally as unsubmitted; no submit endpoint was called.
