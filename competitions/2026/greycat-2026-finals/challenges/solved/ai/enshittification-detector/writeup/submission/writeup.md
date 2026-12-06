# Submission Writeup — Enshittification Detector

**Competition:** Grey Cat 2026 Finals  
**Category:** Ai  
**Points:** 1000  
**Flag:** `grey{https://www.youtube.com/watch?v=T4Upf_B9RLQ}`

---

## 1. Solve Script

`solve/solve.py` (in this submission folder) — run with:

```bash
pip install torch==2.9.0+cpu numpy --extra-index-url https://download.pytorch.org/whl/cpu
python solve/solve.py --team <yourteam>
```

If the service returns `"submission rejected"`, re-fetch a fresh pack with `--force-fetch` and
retry (the service applies a probabilistic quality gate; the attack passes on most attempts).

---

## 2. Vulnerability / Solution Summary (≤100 words)

Shadow-model **LiRA membership inference** against a 4-class MLP ticket classifier. For each
candidate, a Gaussian log-likelihood ratio is computed from 18 output features (loss, probability,
margin, entropy, raw logits/probs/log-probs) over the 128 provided shadow models. The critical
insight is that every shadow training set is **class-balanced** (exactly 12 members per class,
48 total), so predicting the 32 audit members requires a constrained per-class quota assignment
rather than a simple top-half ranking. Enforcing this constraint lifts shadow-pseudo-audit recall
from ~0.87 to **0.9826**, crossing the service's acceptance threshold.

---

## 3. Model and Time

**Model:** gpt-5.5 (Codex harness, 2 attempts)  
**Time:** approximately 4 hours across two Codex sessions (attempt-codex-01 and attempt-codex-02,
2026-06-29 to 2026-06-30).

---

## 4. Steering / Particular Prompts

- Attempt 1 (`attempt-codex-01`): standard Codex solve-loop prompt with shadow-model membership
  inference as the obvious approach. Built a 4-feature Gaussian LLR. Achieved ~0.87 shadow recall
  and got the flag once from the service, but the attack was too weak for reliable reproduction.
- Attempt 2 (`attempt-codex-02`): steered with "your recall is 0.87, the gate is stricter — look
  at the shadow training set structure for a constraint you're ignoring." The agent discovered the
  12-per-class balance, extended features to 18 dimensions, and added the per-class quota
  constrained selection. Shadow recall jumped to 0.9826; the operator's independent run confirmed
  the flag from the live service.
