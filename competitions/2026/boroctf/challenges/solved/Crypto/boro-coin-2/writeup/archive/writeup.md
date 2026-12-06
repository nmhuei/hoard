# Boro Coin 2 · Crypto · 100 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `boroCTF{304402202cbda85fc21f5e62f94d8378d2dad1a05bc5d5522d5a717f2bdf1df13d558ec70220033a47e398c6d81b053a235884c13b41f5618a6fa85715198a09beefdd5c3342}`

## Challenge

A sequel to Boro Coin 1. The challenge tells us:

> "Congratulations! You got their private key! Little problem ... we have no clue what to do with it. Could you generate a signature for us :). Please have the recipient be "Boro_Confiscation_Committee". Since you're emptying the wallet anyway, just reuse the nonce again. Note: This challenge does not contain a flag. You will need to submit the transaction signature (lowercase hex, no prefix) as the flag. Example: boroCTF{3045022100ed...}"

**Remote:** None (offline). No distributed files — all needed data comes from the boro-coin-1 handout (`transactions.json`).

## Recon

Boro Coin 1 (already solved) recovered the `Suspect` wallet's private key:

$$d = \texttt{0x1b7ba9dafeb7c7a30fd8043a656c3ab89509db070dbd48b593d8e266b56ca22d}$$

That solve found that Transaction 4 and Transaction 19 in `transactions.json` shared the same ECDSA $r$ value — proof that the same nonce $k$ was used to sign two different messages. From those two signatures $(r, s_1, h_1)$ and $(r, s_2, h_2)$ the private key was extracted.

This challenge says: "just reuse the nonce again" — meaning we should sign the new confiscation transaction with the same $k$ we already know. The message format (proven in BC1) is:

```
SHA256("sender:recipient:amount")  mod  n
```

The amount must be the current wallet balance of `Suspect`: starting balance $51.42$ plus all incoming transactions minus all outgoing transactions. Computing from `transactions.json`:

$$\text{balance} = 51.42 + 2300.21 - 2319.28 = 32.35$$

(Transaction 13 is a self-transfer and nets zero.)

## Vulnerability / key insight

**ECDSA nonce reuse allows private-key recovery — and signing any new message with that same nonce.**

ECDSA signing on secp256k1 works as follows. Choose a secret per-message nonce $k \in [1, n-1]$. Compute:

$$r = (k \cdot G)_x \bmod n$$

$$s = k^{-1}(h + r \cdot d) \bmod n$$

where $h$ is the message hash and $d$ is the private key. The signature is the pair $(r, s)$, encoded in DER format.

**If $k$ is reused across two messages** ($h_1, s_1$) and ($h_2, s_2$) with the same $r$:

$$s_1 - s_2 \equiv k^{-1}(h_1 - h_2) \pmod{n}$$

Solving for $k$:

$$k = (h_1 - h_2)(s_1 - s_2)^{-1} \bmod n$$

Then $d$ follows from a single signature equation:

$$d = (s_1 k - h_1) r^{-1} \bmod n$$

This is the standard nonce-reuse attack (see also the PlayStation 3 hack, 2010).

**Reusing $k$ for the new transaction** means we already know $k$, so computing the new signature is trivial:

$$r_{\text{new}} = r \quad \text{(same, because } k\text{ is the same)}$$

$$s_{\text{new}} = k^{-1}(h_{\text{new}} + r \cdot d) \bmod n$$

**Low-s normalization** is a Bitcoin/secp256k1 wallet convention: if $s > n/2$, replace $s$ with $n - s$. All 20 original transactions in BC1 use low-s, so the wallet enforces it. For the `Suspect:Boro_Confiscation_Committee:32.35` message the raw $s$ is already $< n/2$, so it is unchanged.

**DER encoding** for an ECDSA signature $(r, s)$ encodes each integer as a signed big-endian byte string prefixed with tag `0x02` and its length, then wraps the pair with tag `0x30` and total length. If the high bit of the first byte of $r$ or $s$ is set (i.e. $r \geq 0x80 \cdot 2^{248}$), a zero byte is prepended to signal positive. Our $r = \texttt{0x2cbd...}$ has high nibble `2`, so no padding needed, and the DER tag is `3044` (66-byte body) rather than `3045`.

## Exploitation

**Step 1 — recover $k$ and $d$ from BC1 nonce-reuse pair (Transaction 4 + Transaction 19).**

Parse the two DER signatures, hash the two messages, and apply the formula:

```python
k = (h1 - h2) * pow(s1 - s2, -1, n) % n
d = (s1 * k - h1) * pow(r, -1, n) % n
```

**Step 2 — validate by re-deriving the original tx DER bit-for-bit.**

Sign Transaction 4's message using the recovered $(k, d)$ and low-s, and compare to the published DER. Bit-for-bit match proves message format, SHA256 reduction, curve arithmetic, and low-s convention are all correct.

**Step 3 — compute wallet balance.**

Sum incoming and outgoing flows from `transactions.json` to get $32.35$.

**Step 4 — forge the confiscation signature.**

```python
msg = "Suspect:Boro_Confiscation_Committee:32.35"
h   = int.from_bytes(sha256(msg.encode()).digest(), 'big') % n
s   = pow(k, -1, n) * (h + r * d) % n
# low-s normalize
if s > n // 2:
    s = n - s
```

**Step 5 — DER-encode and verify.**

```python
der = der_encode(r, s)   # -> bytes
assert ecdsa_verify(h, r, s, Q)  # where Q = d*G
flag = "boroCTF{" + der.hex() + "}"
```

The full script (`solve/attempt-claude-02/solve.py`) reads `transactions.json`, recovers $k$ and $d$, re-derives TX4/TX19 DERs for validation, then outputs the forged signature for multiple candidate amounts (the one with `32.35` is the accepted flag).

## Flag & lesson

```
boroCTF{304402202cbda85fc21f5e62f94d8378d2dad1a05bc5d5522d5a717f2bdf1df13d558ec70220033a47e398c6d81b053a235884c13b41f5618a6fa85715198a09beefdd5c3342}
```

**Why it worked:** nonce reuse in ECDSA is catastrophic — it leaks the private key in one step with only arithmetic. Once $k$ is known, signing any new message is trivial (just compute $s = k^{-1}(h + rd) \bmod n$). The organiser's hint "reuse the nonce again" was both the challenge mechanic and a pointer to the classical attack vector.

**Lesson:** never reuse or predictably generate ECDSA/DSA nonces. Use RFC 6979 deterministic nonce generation. A single repeated $r$ value in any published signature set is an immediate red flag that allows full key recovery with only modular arithmetic — no side-channel or brute force needed.
