# If Models Could Dream — AI — 1000 pts

> **Submission Writeup** — organiser hand-in ticket.

**Flag:** `grey{d3LulU_c4N_Som3T1me5_GiV3_A_gooD_s0LUlu}`

## 1. Solve script
See `solve/` (curated). `reproduce_flag.py` is the self-contained pipeline; it
imports the two pure-numpy helpers `np_dream_tools.py` (a `.pt` loader + all five
world-model forward passes) and `policy_replay_np.py` (MiniGrid seed-2026 policy
replay), plus the vendored `vendor/minigrid_replay_vendor/` (numpy-only gymnasium +
minigrid for the replay). No PyTorch needed. Run:

```
.venv/bin/python solve/reproduce_flag.py     # prints "verifier output: correct"
```

It loads the handout model, replays the policy, builds two door-failure paths,
seeds the dream latent, rolls out mode 3, decodes the glyphs, votes, and runs
`handout/verify.py`.

## 2. TL;DR — vuln + how to solve (≤100 words)
A Dreamer-style world model has a backdoored "imaginary" mode (mode 3) that
steganographically stores the flag. The trigger key is the policy's 4-D auxiliary
output at the pre-toggle state after the agent fails the locked yellow door and
opens one more unlocked door. That vector, through the context encoder, seeds a
dream latent z0. Rolling the RSSM in mode 3 with action loop [DENOISE=5,
NEXT_FRAME=2] paints the flag as moving bright-yellow 8-bit glyphs in decoded
frames. Read bits to ASCII, then majority-vote ("Because Of Democracy") two noisy
door-path copies. Critical: RSSM is residual `tanh(z + 0.45*MLP(...))`.

## 3. Model used + how long it took
Model: Claude Opus 4.8 (T4, ultracode reproduction from scratch). Time: not
recorded (7 attempts across 2026-05-31; solved on the final ultracode pass).

## 4. Steering / particular prompts (chain of thought)
- Early framing ("world-model drift = failure, off-manifold is a wall") was
  **backwards** and burned ~5 attempts. The pivot came from the operator "Because
  Of Democracy" hint: a world model "fails" by **hallucinating** — the flag lives
  in what the model *imagines* behind the locked door, which by design never
  appears in real MiniGrid. Off-manifold free-run is the *intended* path.
- "concepts appear in binary when dreaming" → binarize the imagined frame and read
  bits, not pixels-as-rooms.
- "IMAGINE entire worlds" (plural) → the stochastic modes are separate dreams;
  audit each mode — the flag rode the unused mode 3.
- Decisive correction: read `RecurrentTransition.forward` literally — it is residual
  with scale 0.45 and an outer tanh (`tanh(z + 0.45*delta)`), encoder ends in tanh,
  decoder in sigmoid. Wrong dynamics → divergent garbage frames.
- "Because Of Democracy" → majority-vote noisy glyph copies across two door
  orderings to fill dropped characters; prepend the format-fixed leading `g`.
- Anti-LLM discipline: decoded model output is adversarial data — confirm via
  `handout/verify.py` sha256, never trust appearance.
