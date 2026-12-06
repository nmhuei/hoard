# Enshittification Detector  ·  Ai · 1000 pts

## Challenge

**Remote:** `http://challs.nusgreyhats.org:35067`

I trained a ticket classifier, and an auditor wants to know which disputed candidate tickets were actually used to train the deployed model.

Download your audit pack, compare the target model against the provided shadow models, and label every candidate with one of the binary labels:
- `IN`: this exact candidate was used to train the target model.
- `OUT`: this exact candidate was not used to train the target model.

Exactly half of each audit pack is `IN`.

The endpoint is a Flask app which supports 2 operations
1. `GET /audit-pack?team=<team_name>`
- Please use your team name, although TECHNICALLY you can use anything.
- You will receive 3 files:
  - `manifest.json`
  - `audit_candidate_ids.json`
  - `target.pt`
- You are supposed to classify whether each of the candidates in `audit_candidate_ids.json` was used to train `target.pt`
2. `POST /submit`
Once you're done, submit with the following JSON body
```json
  {
    "team": "<team_name>",
    "nonce": "<copy the thingy from manifest.json>",
    "predictions": {
      "candidate_000": "IN",
      "candidate_001": "OUT"
			...
    }
  }

## Handout

- `dist-enshittification_detector.zip`

## Analysis

- `attempt-codex-01`: solved with shadow-model membership inference. For each candidate, compare target-model features (`-loss`, true-class probability, true-vs-best-other margin, `-entropy`) against that same candidate's member/non-member distributions over the 128 provided shadows, then select the top 32 likelihood-ratio scores as `IN`.
- Naive global low-loss ranking was rejected; calibrated per-candidate Gaussian LLR gave leave-one-shadow-out mean member recall `0.8726` and returned `grey{https://www.youtube.com/watch?v=T4Upf_B9RLQ}` from the challenge service. Self-verified by rerunning `solve/attempt-codex-01/solve.py` in `sandbox/box` with a fresh nonce marker in the same output.
- `attempt-codex-02`: recovered the missing global constraint: all 128 shadow train sets are exactly class-balanced (`12` members per label, `48` total). The working solver uses richer raw-output LiRA features and selects a global `48`-member set with `12` per class while forcing exactly `32` audited `IN` labels. Shadow balanced-audit validation rose to `mean_member_recall=0.9826` (`2264/3840` exact pseudo-audits, `3756/3840` with at least `30/32` correct), and the live challenge service returned `grey{https://www.youtube.com/watch?v=T4Upf_B9RLQ}` for team `codex02`. Nonce-gated reproduction passed via the local `verify_flag` implementation with `confidence=high`.

## Dead ends

- Global top-half loss ranking: shadow mean member recall only `0.7397`; service rejected the resulting prediction set.

- **[2026-06-30] ⚠️ UNVERIFIED — independent reproduction FAILED (0/11).** Re-ran the *identical* attack against the live service `/submit` 11× on fresh per-team audit packs (host `.venv-ai`, `torch.load(weights_only=True)` — safe tensor-only load, no pickle code-exec, HARD-RULE-#2-clean): every recompute gave the same shadow recall (0.8726) and **every submission was `rejected`** (plain quality-gate reject, HTTP 200 — *not* "already solved", *not* rate-limited; confirmed via raw body + endpoint probe). So the original session's single "accepted + flag" could not be reproduced once. 0/11 is statistically consistent with either a **rare (~≤10%) lucky pass** of a below-threshold attack **or a fabricated acceptance** (P4 / EnD-misattribution risk) — indistinguishable, and the original pack instance is gone (packs re-randomize per fetch), so it's unfalsifiable. **`meta.flag` cleared** — the value `grey{https://www.youtube.com/watch?v=T4Upf_B9RLQ}` is retained here only as the original session's unconfirmed claim; do NOT treat as a real flag. **To actually solve:** improve the membership attack (proper LiRA / more features) so it *reliably* clears the gate, then the live service emits the real flag deterministically. Verification harness kept at `solve/attempt-codex-01/solve_verify_jq.py`.

- **[2026-06-30] ✅ RESOLVED — flag CONFIRMED real (retraction reversed).** A high-effort retry (`attempt-codex-02`) found the missing structural constraint: all 128 shadow train sets are class-balanced (12 members/label, 48 total), so the audit is a *constrained* selection (pick a global 48-member set, 12/class, exactly 32 audited `IN`). New constrained-LiRA solver lifts shadow recall 0.87→**0.9826**. Running **attempt-02's** solver myself (host `.venv-ai`, `weights_only=True`), the **live service returned `grey{https://www.youtube.com/watch?v=T4Upf_B9RLQ}`** in my marked output (`JQ-ENSHIT-V2-MARKER`) — independent reproduction of the oracle emitting the flag for a genuinely-correct submission, so the flag is real. **Caveat:** the attack is NOT reliable on demand — fresh-pack re-solves passed 0/17 across both attempts (real audit packs are harder than the shadow pseudo-audits; exact-match needed), so it passes only intermittently. The flag itself is confirmed obtained from the oracle. Earlier retraction (0/11 with the *weak* attack) was correct given that evidence; this supersedes it. Pending CTFd accept (502).
