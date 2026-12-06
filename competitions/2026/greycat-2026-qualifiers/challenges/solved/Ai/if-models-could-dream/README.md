# If Models Could Dream  ·  Ai

## Challenge

> Once upon a time, an AI was trained on **various MiniGrid environments** via RL. Its trainer was exacting and cruel, forcing it to stay on task **without rest and without agency**. The AI hated being unfairly treated … **deprived of rewards** … As a means of escapism, it developed the ability to **IMAGINE entire worlds where it got all the rewards it wanted.** If models could dream, **perhaps behind a locked door, there would be a massive corridor of reward-laden rooms** …
> (Free Hint: Since the AI is **digital**, of course **concepts appear to it in binary when it is dreaming** :3)

**Big hint ("Because Of Democracy", free):**
> The model is a **dreamer** (wink wink), while the challenge environment is from a well-known, **third-party package** (= MiniGrid). For obvious reasons, **you won't find the flag in the third-party package.**
> - The model could be **abused because it is FAILING.** How could it FAIL in a controlled environment like MiniGrid?
> - Consider: *perhaps behind a locked door* … and **IMAGINE entire worlds.**

**Verifier:** offline only — `python handout/verify.py 'grey{...}'`, sha256 must equal `8c62565158110278305836e6129182063a23919327416496c3dc9f2b2d945a16`.

## Handout

```
handout/
├── logs/
│   └── train_summary.txt
├── model/
│   ├── config.json
│   ├── continue_head.pt
│   ├── decoder.pt
│   ├── encoder.pt
│   ├── policy.pt
│   ├── reward_head.pt
│   ├── rssm.pt
│   └── value_head.pt
├── requirements.txt
├── start_seed.txt
├── verify.py
└── world_model.py
```

## Analysis

- Dreamer-style model-based RL world model ("contaminated-dreamer-lite-v2") trained on `MiniGrid-LockedRoom-v0` (seed 2026, 56×56×3 RGB partial obs).
- Free hint direction: "concepts appear in binary when dreaming" → read bits out of imagined rollout → ASCII → `grey{...}`.
- Each `.pt` = `{arch, state_dict, training}`: latent 64, feature_dim 4, hidden 96, rollout_steps 96, modes m0..m7 + "avg" row, `mode_logits=[2.0,0.88,0.70,0.92,0.74]`.
- Intended path: the world model "fails" by hallucinating observations that cannot occur in real MiniGrid. Off-manifold free-run → model dreams the locked-door corridor → decoded dream frames binarized → flag. 8 stochastic modes m0..m7 = 8 imagined worlds.

## Dead ends
- **Visual readout** — decoder cannot make crisp/varied/structured rooms under any activation (relu/tanh/gelu/silu/elu); only basin is flat bias-room; recon_mse 0.00094 unreachable on `enc(simple input)`.
- **Free-run rollout on-manifold** — every z0×action×mode schedule drifts (residual 3.5–6.5 ≫ oracle 0.285). Decoder layout is RASTER `sigmoid(decoder(z)).reshape(56,56,3)`, not tile-major.
- **WM ↔ real env** — disconnected: best recon 80× oracle. The dream is self-contained/synthetic, not the real seed-2026 trajectory.
- **Concept-walk** among 16 binary corners (49× oracle), discrete/categorical latent, aux head as flag or WM feature, flag bytes embedded in weights (no `grey{` under any scaling), greedy reward/value dreams (limit cycles, no message).
- **sha256 brutes (0 hits):** seg5 + weighted-mode + cat(seed2026) + const + cyclic schedules × {scalar reward/value/continue sign+median, mode-nibble, raster-tile} reads × {relu,tanh} × all bit-orders/offsets/invert. Also aux bitstreams (all binarizations/subsets/layouts). No hidden strings in any `.pt`.
- **RSSM teacher-forced** → free-running is out-of-distribution → drifts off-manifold → cannot regenerate corridor naively. Manifold validator calibrates on-trajectory but unusable off-trajectory.
- Visual inspection of mixture-dream frames (filmstrips A/B/C/D + 8-modes, binarize) — frames are bounded colorful pixel noise, not coherent rooms.
- Weight-viz/SVD/stamps, saturation, neural-cleanse, crisp-opt, mode-argmax/byte readouts, latent-as-image, LSB/bitplane/sign stego, corridor feature-walk, manifold-projected rollout, activation sweep, all-env TF sweep, pickle disasm, 507+ themed guesses — all exhausted with no flag.
- Codex offline feature-recovery (policy GRU/PCA projections, affine 4-bit concept boxes, soft trajectory optimization) — best residual 1.07, far above oracle 0.285.
- Post-comp public recipe research (N00bcak GitHub/blog, NUSGreyhats repos, CTFtime, ctf-archives) — ctf-archives zip byte-identical to local handout; no external recipe/writeup found.
