# Blind Devil — Ai (1 pt)

**Flag:** none — no-flag complete-the-task challenge (solve = complete all 100 cubes on the remote service)

## Challenge

> Is this what people mean when they say they blindsolve Rubik's cubes? :0

**Remote:** `nc challs.nusgreyhats.org 35167`

The goal is to solve **100 randomly scrambled 2×2 pocket cubes** on the remote service in as few moves as possible. Your average move count over all 100 cubes is your score (lower is better). There is no flag string — the service submits your score to CTFd automatically after you complete all 100.

**Notes from the challenge description:**
- Authenticate with your CTFd team token.
- The average move count is used to compute your score.

**No flag is emitted.** Completing all 100 cubes is the entire objective.

## Recon

**Handout:** `dist.zip` unpacks to `dist/`:

```
dist/
├── USER_GUIDE.md
├── pow.py
├── requirements.txt
└── rubikscube/
    ├── __init__.py
    ├── cli.py
    ├── core.py
    ├── observations.py
    └── render.py
```

`core.py` defines:
- `CubeState` — permutation + orientation of 8 corner cubies
- `ALL_MOVES` — the 12 quarter-turn face moves (U, D, F, B, L, R and primes)
- `_observe_solved_faces_code_state` — the **observation function**: returns a 6-bit integer where bit $i$ is 1 iff face $i$ is completely solved (all 4 visible stickers on that face share the same color)
- `MOVE_SOURCE_POSITIONS`, `MOVE_ORIENTATION_TRANSITIONS` — move tables

`observations.py` shows:
```python
def observe_solved_faces(state: CubeState) -> SolvedFacesObservation:
    code = _observe_solved_faces_code_state(state)
    return {color: bool(code & (1 << bit)) ...}
```

The oracle exposes **only** whether each of the 6 faces is monochromatic — a **6-bit code** in $[0, 63]$.

**Remote protocol** (`USER_GUIDE.md`):
1. Banner: `INFO rubikscube-server ready`
2. `TOKEN required` — send your CTFd team token
3. `TOKEN ok` → `POW prefix=<p> difficulty=<d>` — solve a SHA-256 leading-zero proof-of-work; send the hex nonce
4. `POW ok` → `CUBE index=1 total=100` / `STATE code=<0..63>` / `READY`
5. Per move command: `move R U F'` (up to 2048 moves per command; 25,000 total per cube)
6. Service replies: `TRACE count=N codes=a,b,c,...` — one observation code per move applied
7. After cube 100: service prints final average and `FINAL`, submitting the score

**Triage insight:** The observation on a randomly scrambled 2×2 almost always reads `code=0` (no face solved). The oracle yields **near-zero bits** of information from the initial state alone.

## Vulnerability / key insight

### The 2×2 state space and God's number

The 2×2×2 Rubik's cube (pocket cube) has:

$$|G| = \frac{8! \cdot 3^8}{24} = 3{,}674{,}160 \text{ reachable states}$$

(fixing one corner cubie to remove the rotation group of order 24). God's number for the 2×2 in the quarter-turn metric is **11**: every state can be solved in at most 11 quarter turns.

### The masked-oracle problem

The handout's observation function returns a **6-bit "solved-faces" code** per state. Crucially:

- Solved state: `code = 63` (all 6 faces solved).
- A random scramble: `code = 0` with very high probability (~97% of the 3.67M reachable states have no fully solved face).

This means:
- You cannot read the cube's state directly.
- The initial observation alone gives **~0 bits** of information about which of the 3.67M states you are in.

### Identification via trace filtering

The key insight is that a **sequence** of moves and their observed codes is far more informative than any single observation. Even though each observation gives essentially 0 bits when `code=0`, consecutive observations while applying a known move sequence form a **unique fingerprint**:

$$\text{trace} = [o_0, o_1, \ldots, o_k], \quad o_t = \text{obs}(s \cdot m_1 m_2 \cdots m_t)$$

For a fixed probe sequence $m_1, m_2, \ldots$ and unknown initial state $s$, the trace rules out all candidate states inconsistent with it. As the probe grows, the candidate set shrinks. Once small enough, BFS solutions can be attempted.

### Algorithm overview

**Phase 1 — Fixed probe + candidate filtering**

Precompute two tables for all 12 moves across all 3.67M states:
- `perm_next[move_index]`: a $40320$-element `uint16` array mapping each corner-permutation rank to its successor rank
- `ori_next[move_index]`: a $3^8 = 6561$-element `uint16` array for orientation ranks

The full state is packed as `state = perm_rank * ORI_BASE + ori_rank`. A single move lookup is two table reads.

Precompute a **dense observation bytearray** `obs_code_dense[state]` over all 3.67M states (all others map to 0). This enables $O(1)$ observation lookup.

Run a seeded random probe sequence in chunks of 44 moves. After each chunk, apply the chunk to every surviving candidate state and prune those whose resulting observation does not match the observed code. A **reachable-orientation filter** (parity constraint on orientation sum mod 3) pre-eliminates ~67% of the state space before the first probe move.

**Phase 2 — Adaptive greedy probing**

When the candidate set shrinks to $\leq 5{,}000$ states and at least 3 "positive" observations (nonzero code) have been seen, switch to adaptive probing: at each step, choose the next move $m^*$ that maximises the expected reduction in candidate set size:

$$m^* = \arg\min_{m} \sum_{c \in [64]} \frac{|S_c|}{|S|} \cdot |S_c|$$

where $S_c = \{s \in S : \text{obs}(s \cdot m) = c\}$. This is equivalent to maximising expected information gain. Up to 20 adaptive moves are applied.

**Phase 3 — BFS solution attempts with forward filtering**

Pre-build a BFS table `near` of all cube states within 8 moves of solved, mapping `state → solution_bytes`. When the candidate set is small enough (threshold $\leq 5{,}000$), try the shortest known solution for the highest-priority candidate:

- Send the solution moves to the remote.
- If the cube is NOT solved, the remote's `TRACE` reveals the post-attempt observation sequence.
- Use this as new evidence to prune the candidate set **forward** (no rollback) — failed attempts are free information.
- Continue trying the next candidate's solution until one succeeds.

**Phase 4 — Cost-aware gating**

Gate the lookahead solution-ordering policy (`adaptive-gated`) on identification cost: only apply the lookahead ordering when the adaptive identification phase took $\geq 6$ steps AND the fixed probe reached $\geq 440$ moves. This avoids expensive reordering on easy cubes (short probe) while benefiting hard ones.

### Move-count optimization trajectory

The algorithm was iterated across 21 solver attempts:

| Attempt | Method | Avg moves / 100 |
|---|---|---|
| codex-01 | naive 2048-move fixed probe | ~2058 |
| codex-02 | reachable-orientation filter + chunk-128 | 713 |
| codex-07 | dense obs table + NumPy | 693 |
| codex-08/09/10 | probe-chunk tuning (104→88→44), seed sweep | 639 → 623 → 577 |
| codex-12/13 | hybrid adaptive after fixed probe | 534 → 514 |
| codex-15 | forward candidate advancement on failed solutions | 483 |
| codex-17/19/20 | cost-aware adaptive + adaptive-gated lookahead | 482.36 → 481.20 → **480.88** |

### Remote infrastructure note

The challenge infra returned `TOKEN failed: authentication unavailable` on every attempt from codex-02 through codex-20 (spanning all of 2026-06-30, concurrent with the finals event). Authentication recovered in attempt-codex-21. This means the local selftest was the primary validation path throughout development, with the remote blocked until the final attempt.

## Exploitation

### Setup

```bash
# From the challenge root dir:
pip install -r handout/dist/requirements.txt   # numpy, etc.

# The solver loads blinddevil_cache.pkl on startup (precomputed tables).
# On first run it builds the cache (~30s, ~70MB).
PYTHONPATH=solve/attempt-codex-11/pydeps:handout/dist \
  python3 writeup/submission/solve/blinddevil_solver.py \
    --forward-solution-tries \
    --solution-sample 200 \
    --solution-policy adaptive-gated \
    --solution-adaptive-threshold 6 \
    --solution-lookahead-min-probe 440 \
    --solution-lookahead-top 24 \
    --cost-aware-adaptive \
    --cost-aware-extra 1 \
    --cost-min-gain 1 \
    remote
```

The solver:
1. Reads the team token from `README.md` (regex `tt_[A-Za-z0-9_\-]+`).
2. Connects, authenticates, solves POW.
3. For each of 100 cubes:
   - Reads `STATE code=<initial>`.
   - If `code == 63`, the cube is already solved — send nothing (it auto-advances).
   - Else run the fixed-probe/adaptive/solution loop, sending move batches and reading `TRACE` lines.
4. Reads `FINAL` / final-output line after cube 100.

### Precomputed cache structure

`blinddevil_cache.pkl` contains:
- `perm_next`, `ori_next`: per-move transition arrays
- `nonzero`: dict of observation code → sorted `array('I')` of states with that code
- `all_nonzero`: merged sorted array of all non-solved-code states
- `obs_code_dense`: bytearray over all 3.67M states (fast $O(1)$ obs lookup)
- `near`: BFS dict `{state: solution_bytes}` up to depth 8 from solved states

### Key code paths

**Candidate filtering after a probe chunk:**
```python
def apply_compiled(state: int, compiled: tuple) -> int:
    pr, orank = unpack(state)
    pmap, omap = compiled
    return pack(pmap[pr], omap[orank])
```
After computing the compiled probe-chunk map, each candidate's successor state is looked up in one vectorised operation (NumPy when available).

**Adaptive move selection:**
```python
# greedy: pick move that minimises sum of squared partition sizes
best_move = min(move_indices, key=lambda mi: score_split(mi, candidates, data))
```

**Forward candidate advancement on failed solution:**
```python
# wrong solution → new trace → filter candidates forward, don't rollback
candidates = [c for c in candidates
              if apply_compiled_many([c], compiled_solution)[0] matches observed_trace]
```

### Remote run result

```
[solve] cube=100 initial_code=0
...
[solve] solution_try=5 len=10 candidates=9
[solve] final output reached
```

All 100 cubes solved. The service printed `FINAL` and submitted the score to CTFd. No flag string is emitted — the completion IS the flag.

## Flag + lesson

**Flag:** none — no-flag complete-the-task challenge. Completing all 100 cubes on the remote triggers the CTFd score submission.

The core lesson is **trace-based state identification under a low-entropy oracle**: when a single observation gives near-zero information, a long sequence of observations along a known trajectory becomes uniquely identifying. This is analogous to active learning with a binary sensor — you do not need to see the state directly if you can probe it systematically and filter. Combining a fixed random probe (fast, cache-friendly) with greedy adaptive probing (information-theoretic, triggered when the candidate set is small) gives the best of both worlds: fast initial narrowing and efficient final disambiguation. Failed solution attempts are not wasted — they are treated as additional probes that advance the candidate set forward, turning every "wrong guess" into evidence.
