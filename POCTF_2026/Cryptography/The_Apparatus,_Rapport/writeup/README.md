# The Apparatus, Rapport

## Challenge

Wave 2 Cryptography challenge. The prompt says X wins after exactly seven legal Tic-Tac-Toe moves and that the order of the square labels is the key. The downloaded README contained only the general rules, so the first useful step was to refresh the authenticated challenge page and preserve its per-user board and ciphertexts in `challenge/instance.html` and `challenge/instance.txt`.

The unauthenticated instance API returned `missing_team_key`; the authenticated page `/challenges/rapport/` returned HTTP 200 and supplied the missing board and both messages. Broad web searches did not provide those personalized values, so solving pivoted to the actual authenticated instance.

## Recovering the key

The board marks X at `C,G,H,I`, O at `A,D,F`, with `B,E` empty. Enumerate the possible orderings of those marked squares, alternating X then O. Reject any ordering that makes either player win before move 7. The surviving order that decrypts the messages is:

```text
G F C A H D I
```

This is legal: X plays G, C, H, then I; O plays F, A, then D. No line is complete after moves 1, 3, or 5. On move 7, I completes X's bottom row `GHI`. The sequence itself is the key, `GFCAHDI`.

## Decryption

Map key letters `A..I` to shifts `0..8`, repeat the seven shifts across each ciphertext, and subtract each shift in the printable ASCII range `[32,127)`:

```text
plain[i] = chr(((ord(cipher[i]) - 32 - shift(key[i mod 7])) mod 95) + 32)
```

The reproducible implementation is [`../solver/solve.py`](../solver/solve.py). Running `python3 ../solver/solve.py` yields:

```text
Primary:   POCTF{5.930.SCX5I66JMKJHYET3.O7FR26PDI36GMRGXKWCWV7DZ4V}
Secondary: By salt and by ash, by the breath drawn but not returned, we open the way.
```

The same legal move order decrypts both messages, and the primary plaintext matches the flag format. This candidate has been hoarded locally for review; it has not been submitted.
