import argparse
import math
import sys
from pathlib import Path

import torch
import torch.nn.functional as F

sys.path.insert(0, "handout/dist-n00bcaks_last_gradient")
from model import load_model  # noqa: E402


ATTEMPT = Path("solve/attempt-codex-01")


def save_pgm(path: Path, img: torch.Tensor, mode: str) -> None:
    x = img.detach().cpu()[0, 0]
    if mode == "minmax":
        x = (x - x.min()) / (x.max() - x.min()).clamp_min(1e-9)
    elif mode == "clip":
        x = x.clamp(0, 1)
    elif mode == "sigmoid":
        x = torch.sigmoid(x)
    else:
        raise ValueError(mode)
    vals = (x * 255).round().to(torch.uint8).flatten().tolist()
    path.write_bytes(b"P5\n64 64\n255\n" + bytes(vals))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--adam", type=int, default=800)
    ap.add_argument("--lbfgs", type=int, default=600)
    ap.add_argument("--lr", type=float, default=0.1)
    args = ap.parse_args()

    torch.set_num_threads(4)
    torch.backends.nnpack.enabled = False
    torch.manual_seed(args.seed)

    model = load_model("handout/dist-n00bcaks_last_gradient/model_weights.pt")
    model.eval()
    params = list(model.parameters())
    dump = torch.load("handout/dist-n00bcaks_last_gradient/gradients.pt", map_location="cpu", weights_only=True)
    target = [g.detach() for g in dump["grads"]]
    y = torch.tensor([int(target[-1].argmin())])
    x = torch.nn.Parameter(torch.randn(tuple(dump["input_shape"])) * 0.3)

    def objective(create_graph: bool = True) -> tuple[torch.Tensor, torch.Tensor]:
        logits = model(x)
        loss = F.cross_entropy(logits, y)
        got = torch.autograd.grad(loss, params, create_graph=create_graph)
        raw = sum((g - t).pow(2).sum() for g, t in zip(got, target, strict=True))
        rel = sum((g - t).pow(2).sum() / t.pow(2).sum().clamp_min(1e-12) for g, t in zip(got, target, strict=True))
        tv = (x[:, :, 1:, :] - x[:, :, :-1, :]).pow(2).mean() + (x[:, :, :, 1:] - x[:, :, :, :-1]).pow(2).mean()
        return raw + 0.0001 * tv, rel

    opt = torch.optim.Adam([x], lr=args.lr)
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

    opt2 = torch.optim.LBFGS([x], lr=0.5, max_iter=args.lbfgs, history_size=100, line_search_fn="strong_wolfe")
    calls = 0

    def closure() -> torch.Tensor:
        nonlocal calls, best
        calls += 1
        opt2.zero_grad(set_to_none=True)
        loss, rel = objective(True)
        loss.backward()
        score = float(rel.detach())
        if score < best[0]:
            best = (score, x.detach().clone(), args.adam + calls)
        if calls % 25 == 0:
            print("lbfgs", calls, "raw", float(loss.detach()), "rel", score)
        return loss

    opt2.step(closure)
    assert best[1] is not None
    for mode in ["minmax", "clip", "sigmoid"]:
        save_pgm(ATTEMPT / f"raw_seed{args.seed}_best_{mode}_step{best[2]:04d}.pgm", best[1], mode)
    print("best_rel", best[0], "step", best[2])


if __name__ == "__main__":
    main()
