# N00bcak's Last Gradient — Ai (1000 pts)

**Flag:** `grey{de_gr4dienT_1eaK4ge_rUnz_D3eP_iNdeeD_1906.08935}`

## Challenge

> N00bcak is training some mysterious Computer Vision model on his 512x B200 cluster and he won't let me see what he's doing!!!! >:((((
>
> I managed to crash one of his GPUs and dump the model and gradient of one training sample out of it. But I can't read it, and I really want to know what he's doing! Please help me? :3

No network service. All artifacts are local.

## Recon

**Handout:** `dist-n00bcaks_last_gradient.zip` unpacks to three files:

```
dist-n00bcaks_last_gradient/
├── model.py           — model definition
├── model_weights.pt   — trained weights (PyTorch state dict)
└── gradients.pt       — dumped per-sample parameter gradients
```

**`model.py` — the architecture:**

```python
class Net(nn.Module):
    def __init__(self) -> None:
        super().__init__()
        self.net = nn.Sequential(
            nn.Conv2d(1, 8, 3, padding=1),
            nn.ReLU(),
            nn.AvgPool2d(2),
            nn.Conv2d(8, 16, 3, padding=1),
            nn.ReLU(),
            nn.AvgPool2d(2),
            nn.Conv2d(16, 32, 3, padding=1),
            nn.ReLU(),
            nn.Flatten(),
            nn.Linear(32 * 16 * 16, 10),
        )
```

A small grayscale CNN: three conv blocks (8→16→32 channels, each halved by AvgPool2d) followed by a fully-connected head with 10 class outputs. Input shape is $1 \times 64 \times 64$ (inferred from the `gradients.pt` `input_shape` field and the spatial arithmetic: $64 / 2 / 2 = 16$).

**`gradients.pt`:** a dict with keys `grads` (a list of gradient tensors, one per parameter), and `input_shape` (the shape of the single training sample whose gradient was captured).

**Triage read:** the task is a gradient-inversion / training-data-reconstruction problem. The flag is *in the training image itself*, rendered as text. Recovering the private sample from its gradient is an instance of the **Deep Leakage from Gradients (DLG)** attack (Zhu, Liu, Han — NeurIPS 2019, arXiv **1906.08935** — the number embedded in the flag).

## Vulnerability / key insight

### Background — Deep Leakage from Gradients

In federated learning a client sends its gradient $\nabla_\theta \mathcal{L}(x, y)$ to a parameter server instead of the raw data $(x, y)$. The insight of Zhu et al. 2019 is that this gradient *uniquely determines* $(x, y)$ for a wide family of networks: a trusted (or compromised) server can solve the inverse problem

$$\hat{x}, \hat{y} = \arg\min_{x', y'} \lVert \nabla_\theta \mathcal{L}(x', y') - \nabla_\theta \mathcal{L}(x, y) \rVert^2$$

starting from a random initialisation. For smooth enough networks (or after enough optimisation steps) this converges to the true sample.

**Why does it work here?** The model is a single-hidden-layer-equivalent in gradient terms: one training sample, cross-entropy loss, batch size 1. Under these conditions:

1. **Label recovery is exact:** for cross-entropy loss with softmax, the final linear layer's bias gradient equals $(p - e_y)$ where $p$ is the softmax output and $e_y$ the one-hot label. The true label is therefore $\arg\min_i \bigl(\nabla_{b_i}\bigr)$ — the index of the most-negative entry. Here class 7 (label = 7).

2. **Input recovery via optimisation:** the gradient w.r.t. the convolutional weights is a function of every intermediate activation, which in turn depends on $x$. Minimising the gradient mismatch over $x'$ (with the now-known label) converges to the private input.

**Total variation regularisation** ($\lambda_{\text{TV}} = 10^{-4}$) is added to the objective to encourage locally smooth pixels, which for a text image significantly sharpens the reconstruction:

$$\mathcal{L}_{\text{inv}} = \underbrace{\sum_l \frac{\lVert \hat{g}_l - g_l^* \rVert^2}{\lVert g_l^* \rVert^2}}_{\text{relative gradient mismatch}} + \lambda_{\text{TV}} \bigl( \lVert \partial_h x' \rVert_2^2 + \lVert \partial_w x' \rVert_2^2 \bigr)$$

**The hard part — glyph reading:** DLG reconstructions at this resolution are noisy. The flag uses heavy leet-speak with mixed case: `de_gr4dienT_1eaK4ge_rUnz_D3eP_iNdeeD`. An automated OCR read will hallucinate a clean ASCII string; the only way to get the exact flag is careful human inspection of the degraded image. The trailing `_1906.08935` — the arXiv ID of the DLG paper itself — is the strongest corroborating cue that the reconstruction is correct.

## Exploitation

### Step 0 — Inspect the gradient tensors (label recovery)

```python
# inspect_tensors.py
import torch, sys
sys.path.insert(0, "handout/dist-n00bcaks_last_gradient")
from model import load_model

grads = torch.load("handout/dist-n00bcaks_last_gradient/gradients.pt",
                   map_location="cpu", weights_only=True)
grad_list = grads["grads"]
bg = grad_list[-1]   # bias of the final Linear(10) layer
print("label =", int(bg.argmin()))   # -> 7
```

The final bias gradient has one large-negative entry at index 7; all other entries are near zero. This gives the training label exactly (no optimisation needed).

### Step 1 — Run DLG inversion

The inversion optimises a dummy input `x'` (initialised as $\mathcal{N}(0, 0.3^2)$) with Adam for 1400 steps (lr = 0.07). A TV term ($\lambda = 10^{-4}$) smooths the image. The best snapshot (lowest relative gradient error) is saved as a PGM file.

Three independent random seeds (3, 4, 5) all converged to the same text layout, confirming a genuine reconstruction rather than noise. Seed 4 achieved the lowest relative error ($7.06 \times 10^{-7}$ at step 1401).

### Step 2 — Read the flag from the reconstruction

The best reconstruction (`raw_seed4_best_minmax_step1401.pgm`) is a min-max normalised 64×64 grayscale image. The flag text wraps across multiple lines. Key glyphs to read carefully:

- `1` vs `l` (leet: `1eak` not `leak`)
- `4` vs `a` (leet: `gr4dienT`, `1eaK4ge`)
- `3` vs `e` (leet: `D3eP`)
- upper/lower case is significant: `T` in `gr4dienT`, `K` in `1eaK4ge`, `U` in `rUnz`, `P` in `D3eP`, `D` in `iNdeeD`
- trailing `_1906.08935` = arXiv paper ID (strong corroboration)

The agent's initial read (`grey{deep_gradient_leaks_need_lots_and_lots}`) was a hallucinated number-free string. The operator's visual re-read of the reconstruction produced `grey{de_gr4dienT_1eak4ge_rUnz_D3eP_iNdeeD_1906.08935}`; the only remaining error was `k` vs `K` — the confirmed flag has capital `K`: `1eaK4ge`.

### Solve scripts

`dlg_raw.py` — the core gradient-inversion engine:

```python
# solve/attempt-codex-01/dlg_raw.py
import argparse, math, sys
from pathlib import Path
import torch
import torch.nn.functional as F

sys.path.insert(0, "handout/dist-n00bcaks_last_gradient")
from model import load_model

ATTEMPT = Path("solve/attempt-codex-01")


def save_pgm(path, img, mode):
    x = img.detach().cpu()[0, 0]
    if mode == "minmax":
        x = (x - x.min()) / (x.max() - x.min()).clamp_min(1e-9)
    elif mode == "clip":
        x = x.clamp(0, 1)
    elif mode == "sigmoid":
        x = torch.sigmoid(x)
    vals = (x * 255).round().to(torch.uint8).flatten().tolist()
    path.write_bytes(b"P5\n64 64\n255\n" + bytes(vals))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed",  type=int,   default=0)
    ap.add_argument("--adam",  type=int,   default=800)
    ap.add_argument("--lbfgs", type=int,   default=600)
    ap.add_argument("--lr",    type=float, default=0.1)
    args = ap.parse_args()

    torch.set_num_threads(4)
    torch.backends.nnpack.enabled = False
    torch.manual_seed(args.seed)

    model = load_model("handout/dist-n00bcaks_last_gradient/model_weights.pt")
    model.eval()
    params = list(model.parameters())
    dump   = torch.load("handout/dist-n00bcaks_last_gradient/gradients.pt",
                        map_location="cpu", weights_only=True)
    target = [g.detach() for g in dump["grads"]]
    y = torch.tensor([int(target[-1].argmin())])          # label from bias grad
    x = torch.nn.Parameter(torch.randn(tuple(dump["input_shape"])) * 0.3)

    def objective(create_graph=True):
        logits = model(x)
        loss   = F.cross_entropy(logits, y)
        got    = torch.autograd.grad(loss, params, create_graph=create_graph)
        raw    = sum((g - t).pow(2).sum()
                     for g, t in zip(got, target, strict=True))
        rel    = sum((g - t).pow(2).sum() / t.pow(2).sum().clamp_min(1e-12)
                     for g, t in zip(got, target, strict=True))
        tv     = ((x[:,:,1:,:] - x[:,:,:-1,:]).pow(2).mean() +
                  (x[:,:,:,1:] - x[:,:,:,:-1]).pow(2).mean())
        return raw + 0.0001 * tv, rel

    opt  = torch.optim.Adam([x], lr=args.lr)
    best = (math.inf, None, -1)
    for i in range(args.adam + 1):
        opt.zero_grad(set_to_none=True)
        loss, rel = objective(True)
        loss.backward()
        opt.step()
        score = float(rel.detach())
        if score < best[0]:
            best = (score, x.detach().clone(), i)
        if i % 100 == 0:
            print("adam", i, "raw", float(loss.detach()), "rel", score)
            save_pgm(ATTEMPT / f"raw_seed{args.seed}_adam{i:04d}_minmax.pgm", x, "minmax")

    for mode in ["minmax", "clip", "sigmoid"]:
        save_pgm(ATTEMPT / f"raw_seed{args.seed}_best_{mode}_step{best[2]:04d}.pgm",
                 best[1], mode)
    print("best_rel", best[0], "step", best[2])


if __name__ == "__main__":
    main()
```

Run with the winning configuration:

```
python3 solve/attempt-codex-01/dlg_raw.py --seed 4 --adam 1400 --lbfgs 0 --lr 0.07
```

Output: `raw_seed4_best_minmax_step1401.pgm` — open at 12× zoom and read carefully.

## Flag + lesson

`grey{de_gr4dienT_1eaK4ge_rUnz_D3eP_iNdeeD_1906.08935}`

**Why it worked:** gradient inversion is possible when batch size = 1 and the network is differentiable throughout. The label is recovered analytically from the final-layer bias gradient; the input is recovered by optimising a pixel tensor to minimise the L2 gradient mismatch, helped by a TV smoothing term. The embedded arXiv ID (`1906.08935` = "Deep Leakage from Gradients", Zhu/Liu/Han, NeurIPS 2019) is both the meta-joke and the strongest confirmation that the reconstruction read correctly.

**Reusable lesson:** DLG is a real federated-learning attack, not just a CTF gimmick. Batch size > 1, gradient clipping, and noise injection (DP-SGD) all weaken it; batch size = 1 with undefended gradients is a complete privacy failure. In a CTF context, the challenge is not the inversion itself (a few hundred lines of PyTorch) but the exact glyph read — leet-speak with mixed casing in a noisy 64×64 image is deliberately adversarial to OCR. When multiple independent seeds agree on the same image layout, trust the reconstruction; then read each glyph by eye.
