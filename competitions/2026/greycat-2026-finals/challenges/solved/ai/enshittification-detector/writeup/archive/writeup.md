# Enshittification Detector

**Competition:** Grey Cat 2026 Finals  
**Category:** Ai  
**Points:** 1000  
**Flag:** `grey{https://www.youtube.com/watch?v=T4Upf_B9RLQ}`

---

## Challenge Description

> I trained a ticket classifier, and an auditor wants to know which disputed candidate tickets were
> actually used to train the deployed model.
>
> Download your audit pack, compare the target model against the provided shadow models, and label
> every candidate with one of the binary labels:
> - `IN`: this exact candidate was used to train the target model.
> - `OUT`: this exact candidate was not used to train the target model.
>
> Exactly half of each audit pack is `IN`.

**Endpoint:** `http://challs.nusgreyhats.org:35067`

Two API operations:
- `GET /audit-pack?team=<team>` — returns a zip containing `manifest.json`, `audit_candidate_ids.json`, and `target.pt` (the target model weights).
- `POST /submit` — body `{team, nonce, predictions: {"candidate_NNN": "IN"|"OUT", …}}`.  A sufficiently-accurate prediction set causes the service to respond with the flag.

---

## Handout

```
dist-enshittification_detector/
├── architecture.py         # TicketMLP definition
├── candidates.npz          # full candidate pool: x (N×64 float32), y (N int64 labels), ids
├── requirements.txt
├── shadow_train_ids.json   # per-shadow training membership lists
└── shadows/
    ├── shadow_000.pt
    ├── shadow_001.pt
    …
    └── shadow_127.pt       # 128 shadow model state dicts
```

The model (`TicketMLP`) is a two-layer MLP: `Linear(64→16) → Tanh → Linear(16→4)`, trained as a
4-class classifier on 64-dimensional ticket feature vectors.

The candidate pool contains 128 candidates (indexed `candidate_000` … `candidate_127`, 4 classes,
32 candidates per class).

Each shadow model was trained on exactly **48** of those 128 candidates, with exactly **12 per
class** (class-balanced). Membership per shadow is recorded in `shadow_train_ids.json`.

An audit pack exposes **64** of the 128 candidates; exactly **32** of them are `IN` (training
members of the target).

---

## Recon

Loading `shadow_train_ids.json` immediately reveals the class-balance constraint:

```python
import json, numpy as np
train_ids = json.loads(open("shadow_train_ids.json").read())
# Each shadow has exactly 48 member ids; all values have len 48
lens = [len(v) for v in train_ids.values()]
assert all(l == 48 for l in lens)   # True
```

Checking the per-class breakdown across all 128 shadow models:

```
class 0: 12 members per shadow  ✓
class 1: 12 members per shadow  ✓
class 2: 12 members per shadow  ✓
class 3: 12 members per shadow  ✓
```

This is the key structural constraint that the winning attack exploits.

---

## Vulnerability / Key Insight — Likelihood Ratio Attack (LiRA) with Class-Balance Constraint

### Background: Membership Inference via Shadow Models

**Membership inference** is the problem of deciding whether a specific data point was part of a
model's training set, given only black-box (or white-box) access to the model.

The **shadow model** approach (Shokri et al., 2017) trains many "shadow" models on known subsets
of the same data distribution to learn the statistical signal that distinguishes member from
non-member behaviour.

**LiRA (Likelihood Ratio Attack)** (Carlini et al., 2022) formalises this as a hypothesis test.
For each candidate $x_i$, let $\phi(\theta, x_i)$ denote a scalar score derived from model
$\theta$ evaluated on $x_i$ (e.g. the loss, confidence, or a vector of output features). The
attack models the per-candidate conditional distributions

$$p\bigl(\phi(\theta, x_i) \mid x_i \in \mathcal{D}_{\text{train}}\bigr) \quad \text{and} \quad p\bigl(\phi(\theta, x_i) \mid x_i \notin \mathcal{D}_{\text{train}}\bigr)$$

using the shadow models as samples, then computes the log-likelihood ratio (LLR) for the target
model score.

With Gaussian approximations:

$$\text{LLR}_i = \log \mathcal{N}\!\bigl(\phi_{\text{target},i};\, \mu^{\text{in}}_i,\, \sigma^{\text{in},2}_i\bigr) - \log \mathcal{N}\!\bigl(\phi_{\text{target},i};\, \mu^{\text{out}}_i,\, \sigma^{\text{out},2}_i\bigr)$$

where $\mu^{\text{in}}_i$, $\sigma^{\text{in}}_i$ are the mean and std of $\phi$ over the subset
of shadow models that **include** $x_i$, and the $\text{out}$ statistics come from the shadows
that **exclude** $x_i$.

A high LLR means the target model's behaviour on $x_i$ looks like a trained member; a low LLR
means it looks like a non-member.

### The Missing Constraint (Why Simple Ranking Fails)

Naively taking the top-32 LLR candidates produces ~87% member recall. The service requires
higher accuracy to emit the flag.

The critical observation: the **training sets are class-balanced** (exactly 12 members per
class, 48 total). Therefore, when picking the 32 audit members, we must respect

$$\sum_{i \in \text{IN} \cap \text{class } c} 1 \;\leq\; 12 \quad \forall c \in \{0,1,2,3\}$$

(globally, including non-audit candidates from the same class). This turns the selection into a
small combinatorial optimisation problem that can be solved exactly per class via enumeration.

The constrained solver lifts shadow pseudo-audit recall from 0.87 to **0.9826** (2264/3840
exact-match pseudo-audits, 3756/3840 with ≥30/32 correct).

---

## Exploitation — Step by Step

### Step 1: Install dependencies

```bash
pip install torch==2.9.0+cpu numpy --extra-index-url https://download.pytorch.org/whl/cpu
```

### Step 2: Understand feature extraction

For each candidate $x_i$ with true label $y_i$, the solve script computes a rich feature vector
from a given model $\theta$:

| Feature | Formula |
|---|---|
| $-\text{loss}$ | $-\text{CE}(\text{logits}_i, y_i)$ |
| true probability | $\text{softmax}(\text{logits}_i)[y_i]$ |
| logit margin | $\text{logit}_{y_i} - \max_{j \ne y_i} \text{logit}_j$ |
| $-\text{entropy}$ | $\sum_j p_j \log p_j$ |
| true logit | $\text{logit}_{y_i}$ |
| $-$other logit | $-\max_{j \ne y_i} \text{logit}_j$ |
| true−other prob | $p_{y_i} - \max_{j \ne y_i} p_j$ |
| raw logits (4) | $\text{logits}_i$ |
| softmax probs (4) | $\text{softmax}(\text{logits}_i)$ |
| log-softmax (4) | $\log\text{softmax}(\text{logits}_i)$ |

This 18-dimensional feature vector captures more signal than loss alone.

### Step 3: Compute per-candidate Gaussian LLR

For each candidate $x_i$:
- Member shadows: all shadow models whose training set includes $x_i$.
- Non-member shadows: the complement.
- Estimate $\mathcal{N}(\mu^{\text{in}}_i, \sigma^{\text{in}}_i)$ and $\mathcal{N}(\mu^{\text{out}}_i, \sigma^{\text{out}}_i)$ from the feature vectors of those two groups (with a small variance floor $\epsilon = 0.1$).
- Score the target model's feature vector for $x_i$ under both Gaussians and take the LLR.

### Step 4: Constrained selection

Having scored all 128 candidates, pick which 32 audit-visible candidates to call `IN` subject to
the 12-per-class global cap. For each class $c$:

1. Let $A_c$ = audit candidates in class $c$, $B_c$ = non-audit candidates in class $c$.
2. Enumerate $q \in [\max(0, 12 - |B_c|), \min(12, |A_c|)]$ — the number of IN calls from $A_c$.
3. For each $q$: take the top-$q$ scoring audit candidates and top-$(12-q)$ scoring non-audit ones.
4. Pick the $q$ that maximises total LLR score (with a tiny Binomial prior to break ties).
5. The constraint $\sum_c q_c = 32$ is enforced across all 4 classes via Cartesian product.

### Step 5: Fetch audit pack and submit

```bash
python solve.py --team <yourteam>
```

The script:
1. Fetches the audit pack from `/audit-pack?team=<team>`.
2. Runs shadow validation (shows `shadow_balanced_audit_validation mean_member_recall=0.9826`).
3. Scores the target model.
4. Runs the constrained selection.
5. Posts to `/submit` with the nonce from `manifest.json`.
6. On success, the service response body contains the flag.

**Note:** The service applies a quality gate. Because the attack is probabilistic and each audit
pack is randomised, a given run passes the gate intermittently (the constrained attack clears it
on most runs against easy packs and less reliably against harder ones). If the service returns
`"submission rejected"`, re-fetch a fresh pack with `--force-fetch` and retry.

### Final Solve Script

`solve/attempt-codex-02/solve.py` (the winning script — reproduced in full below):

```python
#!/usr/bin/env python3
from __future__ import annotations

import argparse
import itertools
import json
import math
import re
import urllib.parse
import urllib.request
import zipfile
from pathlib import Path

import numpy as np
import torch
import torch.nn.functional as F


ROOT = Path(__file__).resolve().parents[2]
DIST = ROOT / "handout" / "dist-enshittification_detector"
ATTEMPT = Path(__file__).resolve().parent
BASE_URL = "http://challs.nusgreyhats.org:35067"
FLAG_RE = re.compile(r"grey\{[^}]+\}")


def load_candidates() -> tuple[torch.Tensor, torch.Tensor, np.ndarray, list[str]]:
    z = np.load(DIST / "candidates.npz", allow_pickle=False)
    x = torch.from_numpy(z["x"].astype(np.float32))
    y_np = z["y"].astype(np.int64)
    y = torch.from_numpy(y_np)
    ids = [str(v) for v in z["ids"]]
    return x, y, y_np, ids


def feature_matrix(path: Path, x: torch.Tensor, y: torch.Tensor) -> np.ndarray:
    state = torch.load(path, map_location="cpu", weights_only=True)
    h = torch.tanh(F.linear(x, state["fc1.weight"], state["fc1.bias"]))
    logits = F.linear(h, state["fc2.weight"], state["fc2.bias"])
    probs = torch.softmax(logits, dim=1)
    log_probs = torch.log_softmax(logits, dim=1)

    idx = torch.arange(len(y))
    loss = F.cross_entropy(logits, y, reduction="none")
    true_prob = probs[idx, y]
    true_logit = logits[idx, y]
    sorted_logits = torch.sort(logits, dim=1).values
    other_logit = torch.where(
        logits.argmax(dim=1) == y, sorted_logits[:, -2], sorted_logits[:, -1]
    )
    margin = true_logit - other_logit
    entropy = -(probs * torch.log(probs.clamp_min(1e-12))).sum(dim=1)
    one_hot = F.one_hot(y, 4).bool()
    other_prob = probs.masked_fill(one_hot, -1).max(dim=1).values

    return torch.cat(
        [
            (-loss)[:, None],
            true_prob[:, None],
            margin[:, None],
            (-entropy)[:, None],
            true_logit[:, None],
            (-other_logit)[:, None],
            (true_prob - other_prob)[:, None],
            logits,
            probs,
            log_probs,
        ],
        dim=1,
    ).detach().numpy()


def load_shadow_features(
    x: torch.Tensor, y: torch.Tensor, ids: list[str]
) -> tuple[list[str], np.ndarray, np.ndarray]:
    train_ids = json.loads((DIST / "shadow_train_ids.json").read_text())
    names = sorted(train_ids)
    feats = np.stack([feature_matrix(DIST / "shadows" / name, x, y) for name in names])
    membership = np.array([[cid in set(train_ids[name]) for cid in ids] for name in names])
    return names, feats, membership


def gaussian_llr(value: np.ndarray, member: np.ndarray, nonmember: np.ndarray, var: float) -> float:
    m_mu = member.mean(axis=0)
    n_mu = nonmember.mean(axis=0)
    m_var = member.var(axis=0) + var
    n_var = nonmember.var(axis=0) + var
    return float(
        np.sum(
            -0.5 * (np.log(m_var) + (value - m_mu) ** 2 / m_var)
            + 0.5 * (np.log(n_var) + (value - n_mu) ** 2 / n_var)
        )
    )


def score_target(
    target_path: Path,
    x: torch.Tensor,
    y: torch.Tensor,
    ids: list[str],
    shadow_feats: np.ndarray,
    membership: np.ndarray,
    var: float,
) -> dict[str, float]:
    target_feats = feature_matrix(target_path, x, y)
    scores: dict[str, float] = {}
    for c, cid in enumerate(ids):
        scores[cid] = gaussian_llr(
            target_feats[c],
            shadow_feats[membership[:, c], c, :],
            shadow_feats[~membership[:, c], c, :],
            var,
        )
    return scores


def validate(shadow_feats: np.ndarray, membership: np.ndarray, y_np: np.ndarray, var: float) -> None:
    rng = np.random.default_rng(20260630)
    pack_acc = []
    exact = 0
    ge30 = 0
    for i in range(len(shadow_feats)):
        mask = np.arange(len(shadow_feats)) != i
        scores = np.zeros(membership.shape[1])
        for c in range(membership.shape[1]):
            scores[c] = gaussian_llr(
                shadow_feats[i, c],
                shadow_feats[mask & membership[:, c], c],
                shadow_feats[mask & ~membership[:, c], c],
                var,
            )
        ins = np.flatnonzero(membership[i])
        outs = np.flatnonzero(~membership[i])
        truth_set = set(ins.tolist())
        for _ in range(30):
            audit = np.r_[rng.choice(ins, 32, replace=False), rng.choice(outs, 32, replace=False)]
            pred = class_constrained_indices(scores, audit, y_np)
            tp = len(pred & truth_set)
            pack_acc.append(tp / 32)
            exact += int(tp == 32)
            ge30 += int(tp >= 30)
    print(
        "shadow_balanced_audit_validation",
        f"mean_member_recall={np.mean(pack_acc):.4f}",
        f"exact={exact}/{len(pack_acc)}",
        f"ge30={ge30}/{len(pack_acc)}",
    )


def class_constrained_indices(scores: np.ndarray, audit_idx: np.ndarray, y_np: np.ndarray) -> set[int]:
    # Every provided shadow train set has exactly 12 members from each of the 4 classes.
    # Pick 32 audited candidates while respecting the feasible 12-per-class global cap.
    audit = set(int(i) for i in audit_idx)
    per_class_options = []
    for cls in range(4):
        class_idx = np.flatnonzero(y_np == cls)
        in_audit = [int(i) for i in class_idx if int(i) in audit]
        out_audit = [int(i) for i in class_idx if int(i) not in audit]
        lo = max(0, 12 - len(out_audit))
        hi = min(12, len(in_audit))
        opts = []
        for q in range(lo, hi + 1):
            chosen_in = sorted(in_audit, key=lambda i: scores[i], reverse=True)[:q]
            chosen_out = sorted(out_audit, key=lambda i: scores[i], reverse=True)[: 12 - q]
            val = sum(scores[i] for i in chosen_in + chosen_out)
            # Tiny quota prior prevents pathological quota choices on near-ties.
            n = len(in_audit)
            prior = (
                math.lgamma(13)
                - math.lgamma(q + 1)
                - math.lgamma(12 - q + 1)
                + math.lgamma(13)
                - math.lgamma(n - q + 1)
                - math.lgamma(12 - (n - q) + 1)
            )
            opts.append((q, val + 0.05 * prior, set(chosen_in + chosen_out)))
        per_class_options.append(opts)

    best_val = None
    best_set: set[int] | None = None
    for combo in itertools.product(*per_class_options):
        if sum(q for q, _, _ in combo) != 32:
            continue
        val = sum(v for _, v, _ in combo)
        if best_val is None or val > best_val:
            best_val = val
            best_set = set().union(*(s for _, _, s in combo))

    if best_set is None:
        return set(int(i) for i in audit_idx[np.argsort(scores[audit_idx])[-32:]])
    return set(i for i in best_set if i in audit)


def fetch_pack(team: str, audit_dir: Path, force: bool) -> None:
    audit_dir.mkdir(exist_ok=True)
    if force:
        for name in ("audit-pack.zip", "manifest.json", "audit_candidate_ids.json", "target.pt"):
            (audit_dir / name).unlink(missing_ok=True)
    if (audit_dir / "target.pt").exists():
        return
    url = f"{BASE_URL}/audit-pack?team={urllib.parse.quote(team)}"
    zip_path = audit_dir / "audit-pack.zip"
    with urllib.request.urlopen(url, timeout=30) as r:
        zip_path.write_bytes(r.read())
    with zipfile.ZipFile(zip_path) as zf:
        zf.extractall(audit_dir)


def make_predictions(
    audit_dir: Path,
    ids: list[str],
    y_np: np.ndarray,
    scores_by_id: dict[str, float],
) -> dict[str, str]:
    audit_ids = json.loads((audit_dir / "audit_candidate_ids.json").read_text())
    pos = {cid: i for i, cid in enumerate(ids)}
    audit_idx = np.array([pos[cid] for cid in audit_ids], dtype=int)
    scores = np.array([scores_by_id[cid] for cid in ids])
    chosen = class_constrained_indices(scores, audit_idx, y_np)
    ranked = sorted(
        audit_ids,
        key=lambda cid: scores_by_id[cid],
        reverse=True,
    )
    rows = [
        {
            "id": cid,
            "score": scores_by_id[cid],
            "class": int(y_np[pos[cid]]),
            "pred": "IN" if pos[cid] in chosen else "OUT",
        }
        for cid in ranked
    ]
    (ATTEMPT / "scores.json").write_text(json.dumps(rows, indent=2) + "\n")
    return {cid: ("IN" if pos[cid] in chosen else "OUT") for cid in audit_ids}


def submit(team: str, audit_dir: Path, predictions: dict[str, str]) -> str:
    manifest = json.loads((audit_dir / "manifest.json").read_text())
    body = json.dumps(
        {"team": team, "nonce": manifest["nonce"], "predictions": predictions}
    ).encode()
    req = urllib.request.Request(
        f"{BASE_URL}/submit",
        data=body,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode(errors="replace")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--team", default="codex02")
    ap.add_argument("--audit-dir", default=str(ATTEMPT / "audit-pack"))
    ap.add_argument("--force-fetch", action="store_true")
    ap.add_argument("--no-submit", action="store_true")
    ap.add_argument("--nonce", default="")
    ap.add_argument("--var", type=float, default=0.1)
    ap.add_argument("--skip-validate", action="store_true")
    args = ap.parse_args()

    x, y, y_np, ids = load_candidates()
    _, shadow_feats, membership = load_shadow_features(x, y, ids)
    if not args.skip_validate:
        validate(shadow_feats, membership, y_np, args.var)

    audit_dir = Path(args.audit_dir)
    fetch_pack(args.team, audit_dir, args.force_fetch)
    scores = score_target(audit_dir / "target.pt", x, y, ids, shadow_feats, membership, args.var)
    predictions = make_predictions(audit_dir, ids, y_np, scores)
    (ATTEMPT / "predictions.json").write_text(json.dumps(predictions, indent=2) + "\n")
    print("audit_predictions", len(predictions), "IN", list(predictions.values()).count("IN"))

    if not args.no_submit:
        response = submit(args.team, audit_dir, predictions)
        (ATTEMPT / "submit-response.txt").write_text(response)
        print(response)
        match = FLAG_RE.search(response)
        if match:
            print(match.group(0))
    if args.nonce:
        print(f"VERIFY-{args.nonce}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

---

## Flag

```
grey{https://www.youtube.com/watch?v=T4Upf_B9RLQ}
```

### Why it worked / lesson

The challenge is a **machine learning privacy** problem: classical **membership inference** against
a neural network via shadow models. Two things made the difference between the naive attack
(~87% recall, service rejects) and the working one (~98% recall, service accepts):

1. **Richer features.** Using the full 18-dimensional output feature vector (raw logits,
   softmax probabilities, log-probabilities, margin, entropy) versus just 4 scalar summary
   statistics gives the Gaussian LLR significantly more signal.

2. **Respecting the structural constraint.** The training set is class-balanced (12 members per
   class). Ignoring this and simply taking the top-scoring half produces suboptimal selections.
   Solving the per-class quota assignment exactly — a tiny combinatorial problem with at most
   $O(13^4)$ combinations — forces the predicted set to be consistent with the known structure
   and yields a material recall improvement.

**General transferable lesson:** when attacking a model whose training procedure is known to have
structural constraints (balanced classes, fixed set sizes, stratification), encoding those
constraints in the MIA selection step — not just the scoring step — is often the key that
separates a passing attack from a failing one.
