# Iihash  ·  crypto · 500 pts

## Challenge

**Remote:** `nc iihash.chals.sekai.team 1337`

Fast hash is good hash. A secret seed makes it even better, right?

> [!CONNECTION]
> nc iihash.chals.sekai.team 1337

## Handout

- `crypto_iihash.tar.gz`

## Analysis

- A 320-byte input is a convenient case for XXH3_128: it uses the long-input accumulator path with four regular stripes plus the final stripe, but no 1024-byte block and no scramble.
- A known 64-bit seed is enough to forge a 320-byte payload for the target digest `b"Give me the flag"`. The attempt in `solve/attempt-gpt-01/known_seed_solver.py` does this by choosing final accumulator words, then realizing them with product-zero lane words where each `(data_word ^ secret_word)` has a zero 32-bit half.
- The local demo in `solve/attempt-gpt-01/demo_local_seed_introspection.py` verifies the construction by reading the local `XXH3Challenge.seed`, forging a payload, and reaching `SEKAI{dummy_flag}` in `flag_mode()`. This is only a local demonstration, not a remote-valid solve.
- If two 320-byte messages differ only in one adjacent lane pair, e.g. lanes 0/1 in every stripe, then after inverting the final avalanche and subtracting the two pre-merge words, the other three XXH3 merge-pair contributions cancel. `solve/attempt-gpt-02/pair_reduction_demo.py` verifies this pair-isolation reduction locally.
- `solve/attempt-gpt-02/pair_seed_z3_probe.py` models only the isolated pair-0 delta equation with ctypes/libz3. The reduced model can recover the high byte when the low 56 seed bits are fixed, which sanity-checks the reduction but does not recover the seed remotely.
- A full 32-bit seed-half guess can be tested with a hash-collision predicate. For aligned regular-stripe words, set the guessed data half equal to the corresponding custom-secret half so the 32x32 product has a zero factor; balance direct same-lane data sums across two messages. `solve/attempt-gpt-03/collision_half_oracle_demo.py` verifies a low32 predicate and, once low32 is known, a high32 predicate.
- Low-weight pair-isolated probes are easier than random pair variants for SMT. `solve/attempt-gpt-03/pair_lowweight_z3_probe.py` uses a one-bit lane-0 variant and models unaligned secret reads with shifts/ors; it recovers the remaining high 12 bits when the low 52 seed bits are fixed, but not the full seed.
- A new seed-recovery route uses 1024-byte no-scramble probes. In lane 0, choose two regular aligned secret-word positions `(t, u)`, set one 32-bit half from a guess, and toggle bit 0 of the other half in opposite directions. The direct accumulator additions cancel, and a hash collision gives a small equation `G(seed_half, guess, t, u) == 0`.
- For low32, the probes set guessed low halves and toggle high bit 0; the unknown high seed bit factors out of both product signs, so collisions depend only on `seed & 0xffffffff`. After low32 is known, the symmetric high32 probe sets guessed high halves and toggles low bit 0.
- Random bit-toggle probe collisions are much more common than exact half matches (about `10^-4` in local simulations). A carry/borrow bit-DP solves the first collision equation for a candidate set, additional collision equations filter it, and the exact half-collision predicates from attempt 03 verify the remaining low/high candidates.
- `solve/attempt-gpt-04/solve.py` combines the collision-equation seed recovery with the known-seed preimage generator. Its fast offline demo recovers a simulated seed and verifies a forged payload for the target digest `b"Give me the flag"`.
- **NEXT STEP (codex-01) — GPT round 4 reports this SOLVED offline; the only remaining step is running it against the LIVE service.** Drive `solve/attempt-gpt-04/solve.py` (+ `known_seed_solver.py` / `xxh3py.py`) against **`nc iihash.chals.sekai.team 1337`**: recover the real 64-bit seed from the live hash oracle, forge the preimage for the target digest, submit, and read back the real `SEKAI{...}` flag. Connecting to the challenge's own service is allowed; build/test in the sandbox if needed. Self-verify the flag round-trips, then report it.

## Dead ends

- Direct SMT recovery of the random 64-bit seed from one or more fixed-message hashes timed out with Z3, Boolector/Bitwuzla, and CVC5 in this attempt.
- The remaining missing step is seed recovery (or equivalent custom-secret recovery) from the permitted hash oracle. Without that, the known-seed forgery cannot be used against the real menu service.
- The pair-isolated Z3 seed equation is smaller than the whole-hash model, but the unconstrained 64-bit seed instance still did not solve in a 5-minute local run; adding more pair variants made the bit-vector instance larger rather than easier.
- Reused aligned secret-word offsets across the 320-byte regular stripes looked promising for product-cancellation identities, but the repeated products land in different accumulator lanes and I did not find a seed-independent target-payload construction from them.
- The seed-half collision predicates are exact but still require about `2^32` oracle equality tests for low32 and another `2^32` for high32. I did not find a way to batch the guesses or turn partial-half guesses into useful leaked bits through XXH3's final folded multiply.
- Rewriting the pair-isolated Z3 model to use whole-word shifts/ors for unaligned secret reads and choosing low-weight variants improved fixed-low-bit diagnostics, but the unconstrained 64-bit seed instance still did not finish locally; a QF_BV solver-for-logic variant was worse.
- Naive active filtering after a first collision was not useful: predicates chosen to be true for a random pivot candidate usually had tiny zero sets among the remaining candidates, so false responses eliminated too little. Passive collection of real probe collisions plus exact verification of small candidate sets was simpler and reliable in local tests.
- The bit-0 toggle equations can leave small affine-looking ambiguities in the top/middle bits of a seed half. Do not require uniqueness from these equations alone; switch to the exact half predicates once the candidate list is small.
