# N00bcak's Last Gradient — Ai

**Flag:** `grey{de_gr4dienT_1eaK4ge_rUnz_D3eP_iNdeeD_1906.08935}`

## 1. Solve script

`writeup/submission/solve/dlg_raw.py` — run with `--seed 4 --adam 1400 --lbfgs 0 --lr 0.07` to reproduce the converged reconstruction; inspect `raw_seed4_best_minmax_step1401.pgm` to read the flag.

## 2. TL;DR (≤100 words)

The handout provides dumped single-sample cross-entropy gradients for a small grayscale CNN. The training label is recovered analytically from the final linear layer's bias gradient (argmin = class 7). The private training image — a 64×64 image of the flag text — is then recovered by the Deep Leakage from Gradients (DLG) attack (arXiv 1906.08935): optimise a random pixel tensor with Adam to minimise the relative L2 mismatch against the dumped gradients, with a small TV regulariser. Three independent seeds converge to the same image. The challenge is reading the heavy-leet, mixed-case glyph string exactly from the noisy reconstruction.

## 3. Model + time

**Harness:** Codex (gpt-5.5), one attempt (`attempt-codex-01`).  
**Approximate wall-clock:** one session (reconstruction converged in ~1400 Adam steps, a few minutes CPU). Operator visual re-read was required to correct the agent's hallucinated glyph read and identify the exact flag.

## 4. Steering / particular prompts

The Codex agent autonomously identified the DLG attack, recovered the label, and ran the inversion — convergence was clean (best relative gradient error $7.06 \times 10^{-7}$). The agent's automated glyph read was wrong (`grey{deep_gradient_leaks_need_lots_and_lots}`). Operator intervention: manual inspection of `raw_seed4_best_minmax_step1401_x12.png` and `processed_seed4_contrast_x16.png` produced the corrected read `grey{de_gr4dienT_1eak4ge_rUnz_D3eP_iNdeeD_1906.08935}`; the residual `k`→`K` correction in `1eaK4ge` was resolved at CTFd submission.
