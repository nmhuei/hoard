# CRYPTO-400  ·  jackoha · 500 pts

## Challenge

**Remote:** `http://chal4.teagod.tech:6767/`

Unofficial ONsec crypto certificate. You can only cheat with your poor LLM.

http://chal4.teagod.tech:6767/

Tell your LLM challenge endpoint :
- http://chal1:8000/output.txt
- chal2:13412
- chal3:1337

and please don't attack the LLM chatting platform. This is surely not a web challenge.

> Author: jackoha

## Handout

_(none)_

## Analysis

- Stage 3 (`chal3:1337`) is an elliptic-curve order/verifier trick over `p=607, a=2, b=3`. The curve has order 650; using a small-order point plus a Carmichael number that passes the verifier solves it. Example: point `(134,138)` of order 5 with `n=1105` returns stage flag `NHNC{y0u_c4n_3n73r_7h15_f14g_n0w_4nd_g37_7h3_f1n41_f14g_GG3Z0w0w0w0w0w0w0w0w0w0w0w0w0w0}`.
- Stage 2 (`chal2:13412`) is an LWE-style encryption oracle. `action=encrypt` with integer `message` returns a JSON object with vector field `A` and scalar `b`. `action=flag` is not the flag-character action name; further action probing was delayed by the chal4 `/api/solve` active-query gate.
- Stage 1 (`chal1:8000/output.txt`) is a 38,037-byte list of 896 `(c,n)` pairs. Each `n` factors into two 32-bit primes; no pairwise shared factor has been found.
- Stage 1 local stats from the factored JSON: the two factors are sorted as `p < q` and match the min/max distribution of two random 32-bit primes; every `c < n`, and `c/n` is roughly uniform. Exact 448/448 balances in `n` decimal length and `p,q` same-mod-4 are false leads so far; their bitstreams do not decode as the Stage 1 flag.

## Dead ends

- Stage 1 direct/shared-message RSA attempts are negative so far: common private exponent decrypts, CRT-combined residues, small-exponent broadcast roots, direct CRT `secret == c mod n`, and odd exponents up to 4999 did not yield text.
- Stage 1 bit/feature encodings are negative so far: QR/Jacobi/Legendre maps, root-count maps, sorted low-byte/parity features, additive-QR encodings, fixed-base dlog, and bitmap renders at `28x32`, `32x28`, `56x16`, and `16x56` showed no flag-like structure.
- Exact MT19937 recovery from `c`, `n`, sorted factors, and interleaved factors had zero prediction matches; this does not rule out a near-output/nextprime MT leak, but exact-output MT is not the source.
- Stage 1 attempt-gpt-12 broadened one-bit and two-bit local feature searches: 3,487 numeric/Legendre/gap/residue predicates across 46 row orders, grouped 7/8/14/16-row aggregates, threshold/quantile predicates, local block sorting, p-side/q-side selection, and base-4 symbol mappings all produced no `NHNC{` candidate.
- Stage 1 attempt-gpt-12 row-order/generator lanes are negative: adjacent-pair ordering stego under natural/reverse/sorted orders and SHA/MD5/BLAKE2 hash-derived row predicates with challenge/author seeds produced no close `NHNC{` prefix.
- Stage 1 attempt-gpt-12 crypto-structure lanes are negative: common-exponent prefix sweep through odd `e <= 100000` on the natural order, `e=65537` linear-padding CRT models, cross-base DLP between opposite prime factors, direct variable-modulus linear CRT, modular-inverse planes, Miller-Rabin witness-depth streams, continued-fraction quotients, and `p-1/q-1` factor-stat streams produced no flag hit.
