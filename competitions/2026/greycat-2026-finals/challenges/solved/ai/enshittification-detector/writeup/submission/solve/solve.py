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
