# BabyZKP — whale120 (500 pts)

**Flag:** `NHNC{wow_i_am_wondering_about_if_there_are_any_in_the_wild_exploitable_zkp_like_this_:D}`

## Challenge

**Remote:** `nc chal.whale-tw.com 51337`

> Baby ZKP Challenge
> `nc chal.whale-tw.com 51337`

Handout: `dist.zip` — a small Python service implementing a (deliberately broken) Schnorr
zero-knowledge identification protocol, run twice back-to-back against two different PRNGs.

## Recon

`dist.zip` unpacks to three files:

- **`challenge.py`** — runs `run_stage()` twice: once with a custom `TLCG` (truncated linear
  congruential generator) as `rng`, once with Python's built-in `random.getrandbits(1024)`
  (`GetRandBits`). Each stage does up to `ORACLE_LIMIT = 0x1337` (4919) rounds of a Schnorr-style
  proof:
  - picks a witness `w = rng.next()` once per stage, publishes `y = pow(2, w, p)`
  - each round: fresh nonce `r = rng.next()`, commitment `a = pow(2, r, p)`, printed to the
    prover; prover sends a challenge `e`; server computes `z = (r + e*w) % pp` where **`pp` is a
    *hidden*, fresh 1024-bit prime generated per round** (never revealed) and prints `z`
  - prover replies `Y`/`N`: `N` just moves to the next round (free re-rolls of `r`), `Y` ends the
    round and the server demands the *actual witness* `w` — only if it matches does the stage pass
  - after both stages pass, `print(flag)`
- **`rng.py`** — `TLCG`: `x = (A*x + C) % p`, returns `x & MASK_BITS` with `MASK_BITS = 512`
  (so `w, r < 2^512`, `A, C` unknown but fixed for the connection). `GetRandBits`: raw
  `random.getrandbits(1024)`, i.e. CPython's stock **MT19937** engine.
- **`secret.py`** — the real flag lives here server-side; the handout only ships a stub
  `NHNC{TEST_ME}`.

Discipline read: this is a **crypto** challenge (not stego/forensics despite living in the
"whale120" category bucket) — a Schnorr-like sigma protocol with two separate randomness-source
bugs layered on top. `challenge.py`'s protocol is *supposed* to be zero-knowledge (you never see
`w`, and each transcript `(a, e, z)` is individually simulatable) — but the server hands you an
**oracle you can query up to 4919 times per stage with adaptively chosen challenges `e`**, and its
"proof" quietly caps the response `z` modulo a hidden `pp` instead of the actual field. Both bugs
below stem from real Schnorr protocol correctly done, but wired to weak/queryable randomness.

## Vulnerability / key insight

**Two independent leaks, one per stage, each teaching a different lesson about "looks like ZK but isn't":**

### Stage 1 — the modulus of `z` is *not* `p`, and you get to choose `e`

In a textbook Schnorr proof, `z = r + e*w` is reduced mod the *group order* (here effectively
`p-1`, since `y=2^w mod p`), and a verifier who sees many `(e, z)` pairs for a *fixed* `w` learns
nothing extra because `z` wraps uniformly. This implementation instead reduces `z` modulo a
**separate hidden 1024-bit prime `pp`**, generated once per round and never disclosed. Since
`w, r < 2^512` (from the `TLCG`'s `MASK_BITS`), and `e` can be up to `~2^1023` (the check only
requires `e.bit_length() >= 1023`), the true value `r + e*w` can be as large as `~2^1535` — vastly
bigger than the 1024-bit `pp` — so `z` *does* wrap, and naively you can't invert it.

But the prover doesn't have to accept a single round: the server lets you say `N` and try again
with a fresh `e` — repeatedly, using the *same* hidden `w` for the whole stage (only `r` re-rolls).
So instead of one query, request many **pairs** of challenges `e0` and `e0 + D` for a chosen gap
`D` and compute the *difference*:

$$z_2 - z_1 \equiv D \cdot w + (r_2 - r_1) \pmod{pp}$$

If `D·w + (r_2-r_1)` stays *strictly below* `pp` (no modular wrap), then the equation holds not
just mod `pp` but as **plain integers**, and dividing by `D` gives `w` up to a small additive error
from the unknown `r_2 - r_1` term (which is bounded, since `r < 2^512`). Concretely:

1. Pick a **coarse gap** `D0 = 2^510`. For several `(e0, e0+D0)` query pairs, `round((z2-z1)/D0)`
   lands within a handful of the true `w` almost every time (occasional pp-wraps get filtered as
   outliers via a median of samples) → gives `w`'s value to within roughly 64 candidates.
2. Pick the **largest safe `D`** such that `D·w_max + noise < 2^1023 ≤ pp` is still guaranteed —
   this maximizes precision per query while staying wrap-free.
3. For each further query pair, compute the tight interval `[L, U]` that `w` must lie in given the
   observed difference and the known bound on `r_2-r_1`, and **intersect** it against the running
   candidate set. After ~30 pairs the intersection collapses to a single integer.
4. Submit that `w` as the witness on an accepting (`Y`) round → stage 1 passes.

**The general lesson:** *any* protocol that reduces a response modulo something other than the
group's real order, combined with a prover-controlled repeat/retry oracle, turns a "supposedly ZK"
transcript into a **noisy linear-equation oracle** on the secret. Difference-of-two-queries +
interval intersection is a classic technique (same shape as HNP / lattice nonce-bias attacks,
just done here with plain integer bounds because the "noise" term is small and one-sided).

### Stage 2 — MT19937 is not a CSPRNG, and its output *leaks a discrete-log-adjacent side channel*

Stage 2 swaps `TLCG` for Python's builtin `random` (Mersenne Twister, MT19937) — `w` and every
round's `r` are raw `getrandbits(1024)` draws from one running MT19937 state. MT19937 is a
19937-bit linear (GF(2)) recurrence with a public, fully deterministic tempering transform; it is
famously **not cryptographically secure** — recovering the full internal state from 624
consecutive raw 32-bit outputs is textbook. Here we don't get raw outputs directly, but the
published commitment `a = pow(2, r, p)` leaks something almost as good:

- `p-1` factors as `2^s · odd`. The **2-adic order** `t = v2(ord_p(2))` (how many times you can
  square a fixed generator `h` of the order-`2^t` subgroup of `⟨2⟩` before hitting 1) tells you
  how many low bits of `r mod 2^t` are recoverable from `a = 2^r mod p`: build a lookup table
  `{ h_v^x mod p : x in [0, 2^v) }` for `v = min(t, V_LEAK)`, and reading `a`'s projection onto
  that order-`2^v` subgroup recovers the **low `v` bits of `r`** directly (this is just the
  Pohlig-Hellman idea restricted to the small 2-power component of the group order).
- Whenever a fresh 1024-bit prime `p` happens to have `v2(ord_p(2)) ≥ V_LEAK=5` (checked cheaply
  per reconnect — about 1-in-32 primes qualify since `ord_p(2) | p-1` and its 2-adic valuation is
  geometrically distributed), each oracle round leaks **5 known low bits of one MT19937
  `getrandbits(1024)` output** (i.e. 5 known bits out of each consecutive 32-bit *sub-word* of the
  underlying `[624 x uint32]` internal generator state, since `getrandbits(1024)` = 32 tempered
  32-bit words concatenated).
- Each `getrandbits(1024)` call consumes 32 consecutive tempered MT words. The temper transform
  (`^= y>>11`, `^= (y<<7)&MAGIC`, `^= (y<<15)&MAGIC`, `^= y>>18`) is **GF(2)-linear** in the raw
  state bits, so "known low 5 bits of tempered output word `k`" is exactly 5 **linear equations
  over GF(2)** in the 19937 raw state bits (tracked symbolically as bitmasks over the 624×32 state
  array, propagated through the twist recurrence exactly like CPython does it internally).
  Collecting `STAGE2_SAMPLES = 3988` rounds (chosen so `3988 × 5 ≈ 19937 + slack`) plus 31 known
  "image constraints" (a raw MT array isn't a full `2^19968`-dim space — only a 19937-dim subspace
  of it is reachable after a twist, and the low 31 bits of `state[0]` and the top word are linked)
  gives a square, full-rank linear system over GF(2). Solving it (via numba-accelerated block
  Gaussian elimination over 64-bit words, since a naive Python bignum XOR-elimination on a
  19937×19937 system is far too slow) recovers the exact MT19937 state → replay the generator
  forward → predict `w` for this stage **before ever revealing it** → submit it as the witness →
  stage 2 passes → flag.

**The general lesson:** *any* PRNG that isn't cryptographically hardened (MT19937, LCGs, xorshift,
...) is a GF(2)-linear (or otherwise algebraic) recurrence, and if a protocol leaks even a *few*
bits per output through an intermediate exponentiation/hash/whatever, those partial-bit leaks
compose into a solvable linear system once you have "enough equations" — you don't need the raw
outputs, partial linear functionals of them suffice.

## Exploitation

Both stages are chained in one TCP session (`nc chal.whale-tw.com 51337`, or a raw socket
`Tube` in the solver):

1. **Connect** → parse the announced `p` for stage 1.
2. **Stage 1**: run the coarse-then-fine interval-intersection attack above to recover `w1` from
   the TLCG, then finish with an accepting (`Y`) round and submit `w1`.
3. **Stage 2**: parse the new `p` for stage 2; compute `t = v2(ord_p(2))`. If `t < 5`, this prime
   doesn't leak enough — the script gives up on that attempt and reconnects for a fresh `p`
   (about 1-in-32 connections have a usable prime; the driver script loops over `--max-attempts`
   connections). If `t ≥ 5`: build the low-5-bit lookup table, collect `STAGE2_SAMPLES=3988`
   low-bit samples over free (`N`) rounds, build and solve the GF(2) MT19937 linear system
   (numba-jitted; needs `numpy`+`numba` since a pure-Python 19937×19937 GF(2) solve is
   impractically slow), recover the state, predict `w2`, submit it on the final accepting round.
4. Server prints the real flag.

Practical wrinkles hit during solving (worth recording for reproducibility):
- The original hand-off script used `int.bit_count()` (Python ≥3.10 only); the sandbox/host venvs
  available were Python 3.9, so a patched copy (`bit_parity()` fallback via `bin(x).count("1")`)
  was required — see `solve/gpt-handoff/solve_babyzkp_py39patched.py` /
  `_instrumented.py` in the original solve tree.
- `numba` compilation + `numpy<2.1` pin needed a disposable venv (numba's ABI wasn't happy with
  numpy 2.1+ at solve time).
- Because roughly 31/32 reconnects draw a stage-2 prime with `v2(ord_p(2)) < 5` (not leaky
  enough), the driver script simply retries whole connections (`--max-attempts 200/300`) until
  a usable prime shows up — this is cheap since stage 1 alone takes only tens of oracle rounds.
- The whole live run (many reconnect attempts + the 3988-sample collection + the ~7-9s numba
  GF(2) solve) was run **detached** (governor job) since it's a multi-minute network-bound loop,
  and self-verified via the nonce-gate (a fresh unique marker echoed alongside the flag in the
  same captured transcript) before the flag was handed to the operator for CTFd submission.

```python
# writeup/submission/solve/solve_babyzkp.py — the script that captured the flag
# (see the full listing in that file; key structure below)

def solve_stage1(t, first_prompt, p, verbose=False):
    # Coarse pass: D0 = 2**510, round((z2-z1)/D0) approximates w to ~64 candidates.
    # Fine pass: pick largest safe D so D*w_max+noise < 2**1023 <= pp (no wrap),
    # intersect per-pair intervals [L, U] against the candidate set until unique.
    ...

def solve_stage2(tube, first_prompt, p, oracle_count, verbose=False):
    # v2(ord_p(2)) >= 5 required; build low-5-bit lookup table via a subgroup of
    # order 2**v inside <2> mod p, collect 3988 samples of low(r) via a = 2**r mod p,
    # assemble the GF(2) linear system over the 624x32-bit MT19937 state
    # (+31 image constraints), solve via numba block Gaussian elimination,
    # replay MT19937 forward to predict w2, submit it.
    ...

def main():
    warm_numba()
    for attempt_no in range(1, args.max_attempts + 1):
        try:
            result = attempt(args.host, args.port, verbose=args.verbose)  # runs both stages
            print(result)
            if result:
                return
        except Exception:
            continue  # unusable stage-2 prime (v2 < 5) -> reconnect and retry
```

Run against the live service:

```bash
python3 solve_babyzkp.py chal.whale-tw.com 51337 --max-attempts 300 -v
```

## Flag + lesson

`NHNC{wow_i_am_wondering_about_if_there_are_any_in_the_wild_exploitable_zkp_like_this_:D}`

It worked because the challenge's "zero-knowledge" proof only looks zero-knowledge on a single,
honestly-generated transcript: giving the prover a **repeatable oracle with adaptively chosen
challenges** breaks that illusion whenever (a) the response is reduced modulo something *other*
than the true group order (turning transcripts into a noisy linear-equation oracle on the secret),
or (b) the underlying randomness source is an algebraic, non-cryptographic PRNG whose outputs (or
even *partial bit leaks* of its outputs via an intermediate exponentiation) satisfy a solvable
linear recurrence. The flag text itself nods at this: real-world "ZKP-like" systems that reuse
weak/queryable randomness or fudge the modulus arithmetic are exploitable exactly the same way.
