# Jurgen's Revenge  (AI — 100)

**Flag:** `grey{h1y4_there_n3el_n4nda_d1dnt_s3e_y0u_0ver_fr0m_ov3r_h3re}`

> **Solved externally by a teammate (the operator's friend) using GPT-5.5
> Thinking; reproduced end-to-end locally with Claude (Opus).** The recovery
> below is fully reproducible from the handout: `solve/solve.py` walks the model
> one character at a time and prints the flag, and the unmodified challenge
> `check.py` accepts it (a one-character mutation is rejected). No flag string
> exists anywhere in the files — it is *recovered* from the verifier, not read.

## 1. Solve script
`solve/` (the only inputs are the handout files `model.pt` / `model.py` /
`alphabet.json`; the scripts auto-locate the handout whether run from this
writeup folder or from the challenge folder's `solve/`):

- `solve/dump_constraints.py` — **step 1**: opens `model.pt` and inspects the
  terminal verifier head. Almost every row of `classifier.output.weight` is ~0;
  only nine carry a large positive weight. For each, it finds the single
  dominant input coordinate of `classifier.features.weight` and maps it back to
  a position in the 202-wide terminal vector `[100 readout | 100 binary | 2
  memory]`. This reveals that acceptance reduces to **five binary guard bits**
  and **two integer memory targets** — everything else is decoration.
  ```bash
  python3 solve/dump_constraints.py
  ```
  Output (abridged):
  ```text
  feature   6: terminal[182] = binary bit 82   (must be > 0)
  feature  46: terminal[177] = binary bit 77    "
  feature  49: terminal[176] = binary bit 76    "
  feature  65: terminal[178] = binary bit 78    "
  feature  83: terminal[180] = binary bit 80    "
  feature  60/66: terminal[200] = memory 0  ->  10572
  feature  18/26: terminal[201] = memory 1  ->   8875
  ```
- `solve/solve.py` — **step 2 (primary)**: greedily extends the payload. From a
  valid prefix, for each of the 37 alphabet symbols it advances the model one
  step and keeps only the symbol that leaves **all five guard bits 76, 77, 78,
  80, 82 positive**. Exactly one survives at every step, so the unique 55-char
  payload falls out in 55 iterations (~2.5 s). It then self-checks via
  `run_payload`.
  ```bash
  OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python3 solve/solve.py
  ```
  Expected output:
  ```text
  grey{h1y4_there_n3el_n4nda_d1dnt_s3e_y0u_0ver_fr0m_ov3r_h3re}
  self-check: {'accepted': True}
  ```
- Final independent check against the unmodified challenge gate:
  ```bash
  cd ../handout    # or the challenge handout/
  OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 \
    python3 check.py 'grey{h1y4_there_n3el_n4nda_d1dnt_s3e_y0u_0ver_fr0m_ov3r_h3re}'
  # -> accepted
  ```

(The `OMP_NUM_THREADS=1 MKL_NUM_THREADS=1` prefix is not logically required; it
just stops PyTorch from spinning up a thread pool for the per-step QR work and
makes the run noticeably snappier.)

## 2. TL;DR — vulnerability & solution
"Jurgen" is **Jürgen Schmidhuber** — the "marginalized from popular Deep
Learning canon" meme — and the hint is correct: `model.pt` is **not a trained
network**, it is a hand-rolled discrete recurrent automaton dressed up as one.
The flag is `grey{<payload>}` with the payload being **55 characters** over
`abcdefghijklmnopqrstuvwxyz0123456789_`, and `check.py` accepts iff
`RevengeModel.run_payload(payload)["accepted"]`.

The model keeps a 102-dimensional state `cell`. Each step it (1) **unpacks**
`cell` through a seeded orthogonal matrix into `packed = [100 sign bits | 2
memory counters]`, (2) recomputes the 100 sign bits as
`sign(W_in·embed(char) + W_ctx·readout(packed) + bias)`, (3) adds a per-step,
per-character increment (`×128`) to the 2 memory counters, and (4) **repacks**
through the next orthogonal matrix. The activation everywhere is a hard
`sign(±1)` — there is nothing to learn or invert numerically.

Two observations break it:

1. **The orthogonal matrices are pure camouflage.** `_cu` is just `_cw`
   transposed (`_cu = _cw.transpose`), so `unpack(pack(x)) = Q^T Q x = x`. The
   QR-seeded matrices only scramble the *raw* state vector; in the meaningful
   `[bits | memory]` coordinates the transform is the identity. (This is also
   why the solve is robust across PyTorch versions: the seed regenerates `_cw`
   self-consistently within a run, and `Q^T Q = I` regardless of the exact RNG
   stream.)

2. **The verifier only checks 7 numbers.** Of the 100+100+2 terminal
   coordinates, `dump_constraints.py` shows acceptance depends on just five
   binary bits being positive and two memory counters hitting `10572` / `8875`.
   And those five bits act as **prefix latches**: from any accepting prefix,
   exactly one next character keeps all five positive after the next step. So
   instead of brute-forcing `37^55`, you walk the automaton greedily — try all 37
   symbols, advance, keep the one that preserves the five guard bits — and the
   unique 55-character payload reconstructs itself one character at a time.

## 3. Model & time
**Method by GPT-5.5 Thinking (teammate / operator's friend), reproduced locally
with Claude (Opus).** The teammate captured the accepted flag on CTFd; we did
not have the string recorded in this workspace, so the work here was a full
local reproduction from their method: read `model.py` to extract the exact
acceptance condition, dump the verifier head to find the five guard bits + two
memory targets, then implement the greedy prefix-latch walk. Local reproduction
was ~15 minutes; the solver itself runs in ~2.5 s.

**Verified (2026-05-31, GMT+8):** `solve/solve.py` reproduces
`grey{h1y4_there_n3el_n4nda_d1dnt_s3e_y0u_0ver_fr0m_ov3r_h3re}` (payload exactly
55 chars), `run_payload` returns `accepted: True`, the unmodified `check.py`
prints `accepted`, and a single-character mutation prints `rejected`. The greedy
walk found **exactly one** surviving symbol at each of the 55 steps, so the
payload is unique — it is recovered, not guessed.

## 4. Steering / prompts (chain-of-thought)
High-level steering that mattered:
- "'Jurgen' = Jürgen Schmidhuber, 'marginalized from DL canon' — this is a
  hand-rolled recurrent automaton, not a learned net. The activation is
  `sign`, so think state machine, not gradient."
- "The QR / orthogonal matrices are camouflage: `_cu` is `_cw` transposed, so
  unpack-then-pack is the identity in the meaningful coordinates. Ignore them and
  track `[100 sign bits | 2 memory counters]` directly."
- "Don't reason about all 202 terminal features — inspect
  `classifier.output.weight`; only a handful are non-zero. Those are the real
  constraints." (-> five binary guard bits + two memory targets.)
- "Those guard bits behave like prefix latches: from a valid prefix, exactly one
  next character keeps all five positive. Walk it greedily instead of brute
  forcing `37^55`."

No search, SAT, or linear-algebra inversion is needed — the greedy walk in
`solve/solve.py` performs the full recovery directly from the handout.

---

### Recovered structure

**State layout** (`config.meta`): `steps n = 55`, `vocab = 37`,
`char_feature_dim = 49`, `binary_dim = 100`, `memory_dim = 2`,
`packed_dim = cell_dim = 102`, `readout_dim = 100`, `gate_dim = 100`,
`evidence_dim = 96`, `seed = 20260528`.

```text
cell (102)  --_unpack(step) = _cu[step] @ cell-->  packed = [ 100 sign bits | 2 memory ]
                                                   _cu = _cw.transpose  =>  unpack(pack(x)) = x
```

**Per-step transition** (`RevengeModel._advance`):

```python
packed       = _cu[step] @ cell                       # [100 bits | 2 memory]
context      = sign(W_readout @ packed + b_readout)   # 100 sign bits
embedding    = embed.weight[char]                     # 49
gates        = sign(W_in[step] @ embedding +          # 100 sign bits
                    W_ctx[step] @ context + bias[step])
binary_next  = gates                                  # 100
memory_next  = packed[100:102] + value[step, char] * 128.0   # 2 integer counters
cell         = _cw[step + 1] @ cat([binary_next, memory_next])
```

**Terminal acceptance** (`RevengeModel._terminal`): with
`terminal = [ readout(packed) (100) | packed (102) ]`,

```python
accepted = ( classifier.output @ sign(classifier.features @ terminal + bias) + b ) > 0
```

`dump_constraints.py` collapses this to seven conditions:

```text
binary bit 76 > 0     binary bit 77 > 0     binary bit 78 > 0
binary bit 80 > 0     binary bit 82 > 0
memory[0] == 10572    memory[1] == 8875        (integer sums, pinned exactly)
```

**The greedy recovery** (`solve.py`): the five guard bits are prefix latches, so

```python
cell = initial_state
for step in range(55):
    survivors = [ch for ch in alphabet
                 if all(unpack(advance(cell, ch))[b] > 0 for b in (76, 77, 78, 80, 82))]
    assert len(survivors) == 1          # exactly one each step => unique payload
    cell = advance(cell, survivors[0])
# payload = h1y4_there_n3el_n4nda_d1dnt_s3e_y0u_0ver_fr0m_ov3r_h3re
```

The recovered payload also lands the two memory counters exactly on
`10572` / `8875`, and `run_payload` / `check.py` both accept — confirming the
five-bit greedy criterion is sufficient and the recovered string is the unique
accepting payload.
