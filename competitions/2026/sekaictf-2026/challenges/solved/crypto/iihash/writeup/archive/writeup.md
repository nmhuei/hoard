# Iihash — Cryptography (500 pts)

**Flag:** `SEKAI{Im4g1n3_U5iNg_LLL_!n_d1ff3rEn7IAL_Cryp7aN@lySis}`

## Challenge

> Fast hash is good hash. A secret seed makes it even better, right?

**Remote:** `nc iihash.chals.sekai.team 1337`

The service presents a two-option menu:
1. Hash — compute `xxh3_128(data, seed=secret_seed).hexdigest()` for any hex-encoded payload
   (must be strictly greater than 256 bytes).
2. Get Flag — submit a payload; if `xxh3_128(data, seed=secret_seed).digest() == b"Give me the flag"`,
   print the flag.

The seed is a fresh `random.getrandbits(64)` per connection and is never revealed.

## Recon

`handout/crypto_iihash/challenge.py` is the entire server. The key constraints:

- `xxhash.xxh3_128` — the real C-accelerated library; we cannot control or read the seed.
- `TARGET_DIGEST = b"Give me the flag"` — a fixed 16-byte string we must preimage.
- Payload minimum: > 256 bytes (strictly), so at least 257 bytes.
- 600-second alarm (`signal.alarm(600)`) — enough for a brute-force-like oracle attack.
- PoW (redpwn) wraps the remote service.

The pure-Python XXH3 model in `solve/attempt-gpt-04/xxh3py.py` faithfully reimplements the
relevant code path and is the basis for every algebraic derivation.

## Vulnerability / key insight

The attack has two independent phases.

### Phase 1 — Seed recovery via bit-toggle collision probes

**XXH3_128 long-input structure.** For inputs longer than 240 bytes, XXH3_128 uses an 8-lane
accumulator. Each 64-byte stripe feeds one `accumulate_512` step:

$$\text{acc}[\ell \oplus 1] \mathrel{+}= d_\ell \pmod{2^{64}}$$
$$\text{acc}[\ell] \mathrel{+}= k_{\ell,\text{lo}} \cdot k_{\ell,\text{hi}} \pmod{2^{64}}$$

where $d_\ell$ is the data word for lane $\ell$, $k_\ell = d_\ell \oplus s_\ell$ is the key word,
and $s_\ell$ is a "custom-secret" word derived as

$$s_\ell = \text{kSecret}[\text{offset} + 8\ell : +8] \pm \text{seed} \pmod{2^{64}}$$

(even-index words use $+$, odd-index words use $-$).

**The probe.** Use 1024-byte messages. For a 1024-byte input there are 15 regular aligned stripes
(lane 0 uses secret indices 0–14) and no 1024-byte scramble. Construct a pair of messages
$(\mathbf{a}, \mathbf{b})$ that differ only in lane 0 of stripe $t$ and lane 0 of stripe $u$:

| message | stripe $t$, lane 0 | stripe $u$, lane 0 |
|---------|-------------------|-------------------|
| $\mathbf{a}$ | $(0 \mathbin\| L_t(g))$ | $(1 \mathbin\| L_u(g))$ |
| $\mathbf{b}$ | $(1 \mathbin\| L_t(g))$ | $(0 \mathbin\| L_u(g))$ |

Here $L_t(g) = (\text{kSecret}_{t,\text{lo}} \pm g) \bmod 2^{32}$ is the low half of the custom-secret
word at stripe $t$ computed with a 32-bit *guess* $g$ substituted for the real seed half.
The high-half toggle is opposite in the two stripes.

Because direct additions cancel (data words have the same low halves), the hash collision condition
$\text{hash}(\mathbf{a}) = \text{hash}(\mathbf{b})$ reduces to the 32-bit equation

$$G_\text{low}(\text{seed\_low}, g, t, u) = \sigma_t \cdot \bigl(L_t(g) \oplus L_t(\text{seed\_low})\bigr) - \sigma_u \cdot \bigl(L_u(g) \oplus L_u(\text{seed\_low})\bigr) = 0$$

where $\sigma_i = +1$ if $s_{i,\text{hi}}$ bit 0 is 0, else $-1$ (the parity of the high-half, with
the unknown $\text{seed\_high}$ bit 0 factoring out of both signs and cancelling).

This equation has the form
"carry-DP over $\text{base}_t \pm x$ XOR $\text{base}_u \pm x$"
and is solvable exactly with a 32-bit carry/borrow DP in $O(2^{17})$ candidates. Each additional
collision equation filters the candidate list multiplicatively. After $\sim 3$ collisions the list
is $O(10^2)$; the exact half-predicate (a 320-byte pair that collides iff
$\text{seed\_low} = g$ exactly) identifies the true value.

The symmetric construction recovers $\text{seed\_high}$ once $\text{seed\_low}$ is known, using
the low-half toggle instead of the high-half toggle.

**Collision rate.** A random probe pair collides with probability $\approx 10^{-4}$, so each
collision requires $\sim 10^4$ oracle queries. The full seed recovery costs $\sim 10^5$ queries
and fits comfortably inside the 600-second window (live run: 163,857 queries, 295 s).

### Phase 2 — Preimage forge via product-zero lanes

With the 64-bit seed recovered, we know the full custom secret and can invert the final state:

1. **Invert the avalanche** (a xor-shift-multiply-xor sequence) on both halves of the target
   digest to obtain target accumulator values $(\text{acc\_lo}^*, \text{acc\_hi}^*)$ before
   `merge_accs`.
2. **Invert `merge_accs`**: choose the 8 accumulator words that produce those pre-merge values
   via the four $\text{fold\_mul}(a \oplus s, b \oplus s)$ terms. The trick is to set three of the
   four pairs so their product contribution is easy to control (two pairs force low contributions
   to a known value; one pair's product is inverted via an enumeration over $\sim 10^5$ candidates
   of $x_0$, exploiting the sparse-zero structure of $A = s_\text{even} \oplus s_\text{odd}$).
3. **Zero-product lane words**: for 5 stripes (4 regular + 1 final, 320 bytes total), construct 5
   data words per lane such that for every word $d$, one 32-bit half of $d \oplus s$ is zero, so
   every product term $k_\text{lo} \cdot k_\text{hi} = 0$. With zero products, `accumulate_512`
   is purely additive: $\text{acc}[\ell \oplus 1] \mathrel{+}= d_\ell$, allowing exact control.
4. The 5-word zero-product solution for each lane is: $d_0 = s_0$, $d_1 = s_1$ (zero key),
   plus 3 more words with forced-zero key halves that sum to the residual.

The 320-byte payload is then fully determined and hashes to the target digest.

## Exploitation

### Step 1 — Connect to the service and solve PoW

`live_solve.py` (attempt-codex-01) handles the redpwn PoW by shelling out to `curl`, then
manages the menu protocol.

### Step 2 — Recover low32 of the seed

Search for 1024-byte probe-pair collisions using `low_probe_pair(g, t, u)`. Each collision gives
a `G_low` equation. `solve_first_low(eq)` runs the carry/borrow bit-DP; subsequent collisions
filter the candidate list. `exact_verify_low_batched` confirms the true `seed_low`.

Live run:
```
[*] Recovering low32 candidate set
    first low collision g=7b5a9ac9, pair=(12,13), tries=1585, candidates=131072
    low collision #2: g=212d8c38, pair=(6,8), tries=15435, 131072->10240
    low collision #3: g=71638547, pair=(3,9), tries=33184, 10240->256
[*] Exact-verifying 256 low32 candidates
    low32 verified after 183 exact tests: af4a8bc8
```

### Step 3 — Recover high32

Same structure, using `high_probe_pair` and `solve_first_high`:

```
[*] Recovering high32 candidate set using low32=af4a8bc8
    first high collision g=54de8610, pair=(0,12), tries=5190, candidates=4194304
    high collision #2: g=944fd9d3, pair=(9,14), tries=9382, 4194304->98304
    high collision #3: g=757a246f, pair=(6,8), tries=5497, 98304->1024
    high collision #4: g=d9d37af5, pair=(7,9), tries=10412, 1024->8
[*] Exact-verifying 8 high32 candidates
    high32 verified after 4 exact tests: 15630af7
[+] recovered seed: 0x15630af7af4a8bc8
```

### Step 4 — Forge the 320-byte preimage

`forge_for_seed(seed)` in `known_seed_solver.py` constructs the payload. Verified live:

```
[+] payload length: 320
[+] digest: 47697665206d652074686520666c6167 target=47697665206d652074686520666c6167 ok=True
```

### Step 5 — Submit and retrieve the flag

```
[+] Target verified. SEKAI{Im4g1n3_U5iNg_LLL_!n_d1ff3rEn7IAL_Cryp7aN@lySis}
[*] total hash queries: 163857; elapsed=295.3s
```

### Solve scripts

The full solve chain lives in:
- `solve/attempt-gpt-04/solve.py` — offline engine: seed-recovery predicates, bit-DP solver,
  exact half-collision predicates, fast demo mode.
- `solve/attempt-gpt-04/known_seed_solver.py` — preimage forger.
- `solve/attempt-gpt-04/xxh3py.py` — pure-Python XXH3_128 model.
- `solve/attempt-codex-01/live_solve.py` — live driver: PoW, batched oracle, flag capture.

Run the live solve (requires redpwn PoW and network access to the challenge service):

```bash
python3 solve/attempt-codex-01/live_solve.py \
  --host iihash.chals.sekai.team --port 1337 \
  --batch-pairs 128 --query-batch 256
```

Or run the offline demo (no network, instantaneous):

```bash
python3 solve/attempt-gpt-04/solve.py --demo-fast
```

Key extract from `solve/attempt-gpt-04/solve.py` — the equation that drives seed recovery:

```python
def G_low(x: int, g: int, t: int, u: int) -> int:
    return (
        low_high_parity_sign(t, x) * (low_half(t, g) ^ low_half(t, x))
        - low_high_parity_sign(u, x) * (low_half(u, g) ^ low_half(u, x))
    )

def low_probe_pair(g: int, t: int, u: int) -> tuple[bytes, bytes]:
    """1024-byte pair colliding iff G_low(seed_low, g, t, u) == 0."""
    a = bytearray(PROBE_LEN)
    b = bytearray(PROBE_LEN)
    lo_t = low_half(t, g)
    lo_u = low_half(u, g)
    off_t = t * 64
    off_u = u * 64
    a[off_t : off_t + 8] = ((0 << 32) | lo_t).to_bytes(8, "little")
    b[off_t : off_t + 8] = ((1 << 32) | lo_t).to_bytes(8, "little")
    a[off_u : off_u + 8] = ((1 << 32) | lo_u).to_bytes(8, "little")
    b[off_u : off_u + 8] = ((0 << 32) | lo_u).to_bytes(8, "little")
    return bytes(a), bytes(b)
```

## Flag + lesson

`SEKAI{Im4g1n3_U5iNg_LLL_!n_d1ff3rEn7IAL_Cryp7aN@lySis}`

**Why it worked.** XXH3's custom-secret construction is linear: the secret words are
$\text{kSecret} \pm \text{seed}$, so every product term $k_\text{lo} \cdot k_\text{hi}$ is a
bilinear function of the secret and the data. By constructing pairs of messages that cancel the
linear (direct-addition) accumulator contributions in two stripes simultaneously, the hash collision
condition collapses to a single 32-bit equation in one seed half. This is a differential technique
applied to the hash's internal accumulation — the title's "d1ff3rEn7IAL" alludes to exactly this.
The preimage then exploits the same linearity in reverse: setting product terms to zero reduces
the accumulation to pure addition, making the state fully invertible.

**Reusable lesson.** When a hash's key schedule is an affine function of a secret, and when the
compression step involves a product $k_\text{lo} \cdot k_\text{hi}$ of key halves, bilinear
differential probes can isolate the secret into equations that are each only half the key width —
halving the search space per probe and enabling efficient recovery via carry/borrow DP.
