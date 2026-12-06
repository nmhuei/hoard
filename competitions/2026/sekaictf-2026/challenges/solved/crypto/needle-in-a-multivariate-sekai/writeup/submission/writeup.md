# needLe in a multivariate sekai — Cryptography

**Flag:** `SEKAI{y0U_f0uND_th3_n33dL3!!!_https://youtu.be/Sloi-L5FHBY}`

## 1. Solve script

`writeup/submission/solve/solve.py` plus the pre-computed trapdoor pickle `writeup/submission/solve/q_coviter9.pkl`.

Run:
```
cd writeup/submission/solve
python solve.py > forged_signature.txt
python get_flag.py
```

## 2. TL;DR (≤100 words)

The scheme is a DEFI-variant quadratic-form signature ($s^T M s = t$, $M$ is a $144 \times 144$ unimodular scramble of a block form with two hidden 80-bit primes $p, q$). The trapdoor frame is a deep-hole direction invisible to BKZ on $M$ or $M^{-1}$. The break is a **signature-covariance attack**: encode the 200 sample signatures as projected-coordinate rows, reduce with iterative `fpylll` BKZ-30, then transform the public form by the recovered basis to expose the block-diagonal trapdoor ($p$, $q$, frame). The trapdoor is fed back into the original signing algorithm to forge a valid signature for `b"STAGE OF SEKAI"`.

## 3. Model + time

The covariance BKZ breakthrough was made by **GPT-5.5 Pro** (`attempt-gpt-05`), continuing a checkpoint from `attempt-gpt-02`. The trapdoor form was confirmed and the forge verified in `attempt-gpt-06` (same model). The flag was captured by **GPT-5.5** (`attempt-codex-03`) via `get_flag.py`.

Prior to this, Claude Opus 4.8 (`attempt-claude-01`, `attempt-claude-02`) fully characterised the scheme and forging pipeline, and Codex (`attempt-codex-01`, `attempt-codex-02`) + GPT (`attempt-gpt-01` through `attempt-gpt-04`) pursued the dual-BKZ and relation-polishing dead ends. Total elapsed time across all attempts: approximately 2–3 days of iterative compute.

## 4. Steering / prompts

- Human steering triggered the handoff to GPT after 4 local sessions (Claude + Codex) saturated on dual-BKZ and relation-search without result ("LOOP DECISION" marker in README).
- The decisive prompt to GPT-05 was to **revisit the signature-covariance lane** specifically, continuing the `cov_cont9999_best.pkl` checkpoint from `attempt-gpt-02` instead of resuming the near-forgery relation search. Prior GPT sessions had treated the covariance path as a side exploration; this attempt made it the primary attack.
- No other special steering; the BKZ iteration count (9 passes of BKZ-30) was determined empirically by monitoring the `(min, median, max)` scaled length statistics until they reached the hidden-coordinate scale of $\approx 4$.
