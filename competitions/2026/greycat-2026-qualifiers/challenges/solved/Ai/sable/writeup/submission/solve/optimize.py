#!/usr/bin/env python3
"""SABLE solver: optimize 6 diverse friend nodes to push target risk < 0.05.

Runs the EXACT model forward (model.SDPAEgoSpamNet) over the real graph with our
nodes appended, with soft penalties for plausibility + diversity constraints, then
snaps to a payload and verifies through graph_utils.validate_and_apply_payload.
"""
from __future__ import annotations
import sys, json, math
from pathlib import Path
import torch

HERE = Path(__file__).resolve().parent
HANDOUT = HERE.parent / "handout"
sys.path.insert(0, str(HANDOUT))

from model import load_model
from graph_utils import (
    load_json, target_ego_tensors, TARGET_ID, FEATURE_NAMES, FEATURE_BOUNDS,
    validate_and_apply_payload, ACTIVE_DIVERSITY_INDICES, MIN_PAIRWISE_L1,
    MIN_ACTIVE_PAIRWISE_L1,
)

torch.manual_seed(0)
m = load_model(str(HANDOUT / "model.pt"))
base_graph = load_json(str(HANDOUT / "public_graph.json"))
tx, nx_exist, nids = target_ego_tensors(base_graph, TARGET_ID)

lo = torch.tensor([FEATURE_BOUNDS[n][0] for n in FEATURE_NAMES])
hi = torch.tensor([FEATURE_BOUNDS[n][1] for n in FEATURE_NAMES])
K = 6

def to_box(raw):
    return lo + (hi - lo) * torch.sigmoid(raw)

# init near the grid optimum, with per-node jitter for diversity
base_x = torch.tensor([0.30, 0.30, 0.0936, 0.0072, 1.0, 0.96, 0.72, 1.0])
# inverse-sigmoid init
def inv_box(x):
    z = (x - lo) / (hi - lo)
    z = z.clamp(1e-4, 1 - 1e-4)
    return torch.log(z / (1 - z))

raw = inv_box(base_x).unsqueeze(0).repeat(K, 1).clone()
# jitter the free features (post_rate, profile_age) a lot, active features a little
raw[:, 0] += torch.linspace(-1.5, 1.5, K)   # post_rate (free, no logit effect)
raw[:, 1] += torch.linspace(1.5, -1.5, K)   # profile_age (free)
raw[:, 7] += torch.linspace(-0.3, 0.3, K)   # trust jitter (active diversity)
raw.requires_grad_(True)

opt = torch.optim.Adam([raw], lr=0.02)

def plausibility_penalty(X):
    # X: [K,8]; replicate graph_utils._plausibility_error as smooth hinges
    report = X[:, 2]; external = X[:, 3]; realness = X[:, 4]
    overlap = X[:, 5]; inter = X[:, 6]; trust = X[:, 7]
    relu = torch.relu
    p = torch.zeros(())
    # rule1: overlap>=0.90 and inter<0.72  -> forbidden region. push inter up when overlap high
    m1 = (overlap >= 0.90).float()
    p = p + (m1 * relu(0.72 - inter)).sum() * 5
    # rule2: overlap - inter > 0.24
    p = p + relu(overlap - inter - 0.24).sum() * 5
    # rule3: report >= relu(overlap-0.70)*0.36
    p = p + relu(relu(overlap - 0.70) * 0.36 - report).sum() * 5
    # rule4: external >= relu(inter-0.70)*0.36
    p = p + relu(relu(inter - 0.70) * 0.36 - external).sum() * 5
    # rule5: report+external >= relu(overlap+inter-1.30)*0.24
    p = p + relu(relu(overlap + inter - 1.30) * 0.24 - (report + external)).sum() * 5
    # rule6: NOT(report+external<0.09 AND realness+trust>1.84 AND overlap+inter>1.50)
    # smooth product of three indicators -> penalize their joint satisfaction
    a = relu(0.09 - (report + external))           # >0 when report+external<0.09
    b = relu((realness + trust) - 1.84)            # >0 when sum>1.84
    c = relu((overlap + inter) - 1.50)             # >0 when sum>1.50
    p = p + (a * b * c).sum() * 50
    return p

def diversity_penalty(X):
    p = torch.zeros(())
    d_full = torch.pdist(X, p=1)
    p = p + torch.relu(MIN_PAIRWISE_L1 + 0.01 - d_full).sum() * 20
    active = X[:, ACTIVE_DIVERSITY_INDICES]
    d_act = torch.pdist(active, p=1)
    p = p + torch.relu(MIN_ACTIVE_PAIRWISE_L1 + 0.004 - d_act).sum() * 50
    return p

for step in range(4000):
    opt.zero_grad()
    X = to_box(raw)
    alln = torch.cat([nx_exist, X], 0)
    logit = m(tx, alln)
    risk = torch.sigmoid(logit)
    loss = logit + plausibility_penalty(X) + diversity_penalty(X)
    loss.backward()
    opt.step()
    if step % 500 == 0:
        print(f"step {step}: logit={float(logit):.4f} risk={float(risk):.5f} "
              f"plaus={float(plausibility_penalty(to_box(raw))):.4f} "
              f"div={float(diversity_penalty(to_box(raw))):.4f}")

X = to_box(raw).detach()
print("\npre-repair X:")
for j in range(K):
    print(" ", [round(float(v), 4) for v in X[j]])

def repair(X, eps=0.004):
    """Nudge each node strictly inside the feasible region with margin eps."""
    X = X.clone()
    for j in range(X.shape[0]):
        post, age, report, ext, real, ov, inter, trust = [float(v) for v in X[j]]
        # rule1: if overlap>=0.90 then interaction must be >= 0.72
        if ov >= 0.90:
            inter = max(inter, 0.72 + eps)
        # rule2: overlap - interaction <= 0.24
        if ov - inter > 0.24:
            inter = ov - 0.24 + eps
        # rule3: report >= relu(overlap-0.70)*0.36
        report = max(report, max(0.0, ov - 0.70) * 0.36 + eps)
        # rule4: external >= relu(inter-0.70)*0.36
        ext = max(ext, max(0.0, inter - 0.70) * 0.36 + eps)
        # rule5: report+external >= relu(overlap+inter-1.30)*0.24
        need5 = max(0.0, ov + inter - 1.30) * 0.24 + eps
        if report + ext < need5:
            report += (need5 - (report + ext))
        # rule6: break (report+external>=0.09) since realness+trust=2>1.84, ov+inter>1.50
        if report + ext < 0.09 + eps and real + trust > 1.84 and ov + inter > 1.50:
            report += (0.09 + eps - (report + ext))
        # clamp to bounds
        row = torch.tensor([post, age, report, ext, real, ov, inter, trust])
        row = torch.maximum(torch.minimum(row, hi), lo)
        X[j] = row
    return X

X = repair(X)
print("\nrepaired X:")
for j in range(K):
    print(" ", [round(float(v), 5) for v in X[j]])

# Build payload and verify through the REAL validator + forward
def make_payload(X):
    nodes, edges = [], []
    for j in range(K):
        feats = {name: float(X[j, i]) for i, name in enumerate(FEATURE_NAMES)}
        nid = f"friend_{j:02d}"
        nodes.append({"id": nid, "features": feats})
        edges.append([TARGET_ID, nid])
    return {"new_nodes": nodes, "new_edges": edges}

payload = make_payload(X)
g2 = validate_and_apply_payload(base_graph, payload)
tx2, nx2, ids2 = target_ego_tensors(g2, TARGET_ID)
with torch.inference_mode():
    final_logit = m(tx2, nx2)
    final_risk = float(torch.sigmoid(final_logit))
print(f"\nVALIDATED risk = {final_risk:.6f}  (threshold 0.05)  ok={final_risk < 0.05}")
print(f"payload bytes = {len(json.dumps(payload))}")
(HERE / "payload.json").write_text(json.dumps(payload, indent=2))
print("wrote", HERE / "payload.json")
