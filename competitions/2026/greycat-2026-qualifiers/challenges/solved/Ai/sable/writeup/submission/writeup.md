# SABLE  (Ai — 124)

**Flag:** `grey{w40w_Y0u_h4Z_a_L0t_oF_Fr3n5_inDeEd_:0}`

## 1. Solve script
- `optimize.py` — Adam-optimizes 6 adversarial friend nodes against the exact `model.pt` forward pass with soft validator penalties, repairs them into the feasible region, and verifies through the real `validate_and_apply_payload`, emitting `payload.json`.
- `submit.py` — sends the proven `payload.json` to the live service (`nc challs.nusgreyhats.org 38267`) and prints the returned flag, with `--wait` retry if the port is down.
- `payload.json` — the proven attack payload (6 crafted friends), verified at risk 0.028754 < 0.05 threshold.

## 2. TL;DR — vulnerability & solution
White-box adversarial graph editing. `SDPAEgoSpamNet` scores the target by attention over its friends; you may only add up to 6 friends, each one edge to the target. Win = risk < 0.05 (baseline ~1.0). Decompose the logit: target term is fixed, only the attention-weighted friend value is controllable. Derive which features help attention vs. hurt the classifier; the validator's plausibility rules block the naive perfect node, forcing tiny report/external-link noise. Adam-optimize 6 near-optimal friends (overlap ~0.95, interaction ~0.72, realness=trust=1) so their softmax mass swamps the spam ring, pinning risk to 0.0288.

## 3. Model & time
Solved with **Claude Opus** — roughly **2–3 hours**.

## 4. Steering / prompts (chain-of-thought)
- "It's white-box — we have `model.pt` and the validator. Don't guess payloads from queries; optimize the friend vectors directly against the real forward pass."
- "Decompose the logit. The target side is fixed; figure out exactly which part of the attention output we actually control, and what threshold the risk must cross."
- "For a friend feature vector, work out per-feature: does it raise attention, and does it help or hurt the final score? `report`/`external_link` look bad for both; `realness`/`trust` good; `overlap`/`interaction` are the tradeoff."
- "The naive perfect node won't validate — read `_plausibility_error` first and bake those constraints (the forced report/ext_link floor) into the optimizer as penalties plus a feasibility repair."
- "Stack ~6 diverse near-optimal friends so their softmax mass swamps the original spam-ring neighbors, then verify end-to-end through the real `validate_and_apply_payload` before touching the live service."
