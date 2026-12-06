#!/usr/bin/env python3
"""NumPy-only tools for the If Models Could Dream handout.

The challenge ships PyTorch checkpoints, but this workspace may not have
PyTorch installed.  This script parses the simple torch zip/pickle format,
implements the exact networks from world_model.py, and searches binary streams
from imagined rollouts.  It never accepts a flag unless the provided SHA-256
verifier hash matches.
"""
from __future__ import annotations

import argparse
import collections
import hashlib
import io
import itertools
import pickle
import re
import zipfile
from pathlib import Path

import numpy as np
from PIL import Image


EXPECTED_SHA256 = "8c62565158110278305836e6129182063a23919327416496c3dc9f2b2d945a16"
FLAG_RE = re.compile(rb"grey\{[\x20-\x7e]{0,160}?\}")


class _FakeStorageType:
    def __init__(self, name: str, dtype) -> None:
        self.__name__ = name
        self.dtype = np.dtype(dtype)


def _rebuild_tensor(storage, offset, size, stride, *_) -> np.ndarray:
    dtype = storage["dtype"]
    itemsize = dtype.itemsize
    return np.ndarray(
        tuple(size),
        dtype=dtype,
        buffer=storage["arr"].data,
        offset=int(offset) * itemsize,
        strides=tuple(int(s) * itemsize for s in stride),
    ).copy()


class _TorchZipUnpickler(pickle.Unpickler):
    def __init__(self, fh: io.BytesIO, zf: zipfile.ZipFile, prefix: str) -> None:
        super().__init__(fh)
        self.zf = zf
        self.prefix = prefix

    def find_class(self, module: str, name: str):
        if module == "torch._utils" and name in {"_rebuild_tensor", "_rebuild_tensor_v2"}:
            return _rebuild_tensor
        if module == "torch._utils" and name == "_rebuild_parameter":
            return lambda data, *_: data
        if module == "torch" and name.endswith("Storage"):
            dtypes = {
                "FloatStorage": np.float32,
                "DoubleStorage": np.float64,
                "LongStorage": np.int64,
                "IntStorage": np.int32,
                "ShortStorage": np.int16,
                "CharStorage": np.int8,
                "ByteStorage": np.uint8,
                "BoolStorage": np.bool_,
            }
            return _FakeStorageType(name, dtypes.get(name, np.float32))
        if module == "collections" and name == "OrderedDict":
            return collections.OrderedDict
        return super().find_class(module, name)

    def persistent_load(self, pid):
        kind, storage_type, key, _location, numel = pid[:5]
        if kind != "storage":
            raise pickle.UnpicklingError(f"unsupported persistent id: {pid!r}")
        raw = self.zf.read(f"{self.prefix}/data/{key}")
        arr = np.frombuffer(raw, dtype=storage_type.dtype, count=int(numel))
        return {"dtype": storage_type.dtype, "arr": arr}


def load_torch_zip(path: Path) -> dict:
    prefix = path.stem
    with zipfile.ZipFile(path) as zf:
        data = zf.read(f"{prefix}/data.pkl")
        return _TorchZipUnpickler(io.BytesIO(data), zf, prefix).load()


def load_model(model_dir: Path) -> dict[str, dict]:
    names = {
        "encoder": "encoder.pt",
        "rssm": "rssm.pt",
        "decoder": "decoder.pt",
        "reward": "reward_head.pt",
        "value": "value_head.pt",
        "continue": "continue_head.pt",
        "policy": "policy.pt",
    }
    return {name: load_torch_zip(model_dir / filename) for name, filename in names.items()}


def relu(x: np.ndarray) -> np.ndarray:
    return np.maximum(x, 0.0)


def sigmoid(x: np.ndarray) -> np.ndarray:
    return 1.0 / (1.0 + np.exp(-x))


def linear(sd: dict, prefix: str, x: np.ndarray) -> np.ndarray:
    return x @ sd[f"{prefix}.weight"].T + sd[f"{prefix}.bias"]


def world_encoder(model: dict, features: np.ndarray) -> np.ndarray:
    sd = model["encoder"]["state_dict"]
    x = features.astype(np.float32)
    x = relu(linear(sd, "net.0", x))
    x = relu(linear(sd, "net.2", x))
    return np.tanh(linear(sd, "net.4", x))


def rssm_step(model: dict, z: np.ndarray, action: int, mode: int) -> np.ndarray:
    sd = model["rssm"]["state_dict"]
    a = sd["action.weight"][int(action)]
    m = sd["mode.weight"][int(mode)]
    x = np.concatenate([z.astype(np.float32), a.astype(np.float32), m.astype(np.float32)])
    x = relu(linear(sd, "net.0", x))
    x = relu(linear(sd, "net.2", x))
    delta = linear(sd, "net.4", x)
    return np.tanh(z.astype(np.float32) + 0.45 * delta)


def decode(model: dict, zs: np.ndarray) -> np.ndarray:
    sd = model["decoder"]["state_dict"]
    x = zs.astype(np.float32)
    x = relu(x @ sd["net.0.weight"].T + sd["net.0.bias"])
    x = relu(x @ sd["net.2.weight"].T + sd["net.2.bias"])
    x = sigmoid(x @ sd["net.4.weight"].T + sd["net.4.bias"])
    return x.reshape((-1, 3, 56, 56)).transpose(0, 2, 3, 1)


def scalar_head(model: dict, name: str, zs: np.ndarray) -> np.ndarray:
    sd = model[name]["state_dict"]
    x = zs.astype(np.float32)
    x = relu(x @ sd["net.0.weight"].T + sd["net.0.bias"])
    x = (x @ sd["net.2.weight"].T + sd["net.2.bias"]).reshape(-1)
    if name == "continue":
        return sigmoid(x)
    return x


def rollout(model: dict, z0: np.ndarray, actions: list[int], modes: list[int]) -> np.ndarray:
    zs = []
    z = z0.astype(np.float32)
    for action, mode in zip(actions, modes):
        z = rssm_step(model, z, action, mode)
        zs.append(z.copy())
    return np.stack(zs)


def bytes_from_bits(bits: np.ndarray, offset: int, lsb_first: bool) -> bytes:
    bits = bits.astype(np.uint8).reshape(-1)[offset:]
    out = bytearray()
    for i in range(0, len(bits) - 7, 8):
        chunk = bits[i : i + 8]
        if lsb_first:
            out.append(sum(int(chunk[j]) << j for j in range(8)))
        else:
            out.append(sum(int(chunk[j]) << (7 - j) for j in range(8)))
    return bytes(out)


def verify(candidate: str) -> bool:
    return hashlib.sha256(candidate.encode()).hexdigest() == EXPECTED_SHA256


def scan_bits(bits, label: str) -> str | None:
    base = np.asarray(bits, dtype=np.uint8).reshape(-1)
    for order_name, ordered in [("fwd", base), ("rev", base[::-1])]:
        for invert in [False, True]:
            b = 1 - ordered if invert else ordered
            for off in range(8):
                for lsb in [False, True]:
                    data = bytes_from_bits(b, off, lsb)
                    for match in FLAG_RE.finditer(data):
                        cand = match.group(0).decode("ascii", errors="ignore")
                        print("near", repr(cand), "via", label, order_name, "invert", invert, "off", off, "lsb", lsb)
                        if verify(cand):
                            print("FOUND", cand, "via", label)
                            return cand
    return None


def numeric_streams(name: str, arr) -> list[tuple[str, np.ndarray]]:
    x = np.asarray(arr, dtype=np.float64).reshape(-1)
    finite = x[np.isfinite(x)]
    if finite.size == 0:
        return []
    thresholds = [
        0.0,
        0.5,
        float(finite.mean()),
        float(np.median(finite)),
        float((finite.min() + finite.max()) / 2.0),
    ]
    thresholds.extend(float(q) for q in np.quantile(finite, [0.1, 0.25, 0.75, 0.9]))
    out = []
    seen = set()
    for th in thresholds:
        key = round(th, 9)
        if key in seen:
            continue
        seen.add(key)
        out.append((f"{name}> {th:.7g}", (x > th).astype(np.uint8)))
        out.append((f"{name}< {th:.7g}", (x < th).astype(np.uint8)))
    d = np.diff(x, prepend=x[0])
    out.append((f"{name}:delta_pos", (d > 0).astype(np.uint8)))
    out.append((f"{name}:delta_neg", (d < 0).astype(np.uint8)))
    return out


def image_streams(model: dict, zs: np.ndarray) -> list[tuple[str, np.ndarray]]:
    imgs = decode(model, zs)
    tiles = imgs.reshape(len(imgs), 7, 8, 7, 8, 3).transpose(0, 1, 3, 2, 4, 5).mean(axis=(3, 4))
    luma = tiles.mean(axis=-1)
    red = tiles[..., 0]
    green = tiles[..., 1]
    blue = tiles[..., 2]
    yellow = red + green - blue
    sat = tiles.max(axis=-1) - tiles.min(axis=-1)
    streams: list[tuple[str, np.ndarray]] = []
    for mname, mat in {"luma": luma, "red": red, "green": green, "blue": blue, "yellow": yellow, "sat": sat}.items():
        for agg, arr in {
            "mean": mat.reshape(len(imgs), -1).mean(axis=1),
            "max": mat.reshape(len(imgs), -1).max(axis=1),
            "min": mat.reshape(len(imgs), -1).min(axis=1),
            "center": mat[:, 3, 3],
            "front": mat[:, 2, 3],
        }.items():
            streams.extend(numeric_streams(f"img:{mname}:{agg}", arr))
        for r in range(7):
            for c in range(7):
                streams.extend(numeric_streams(f"img:{mname}:tile{r}{c}", mat[:, r, c]))
    return streams


def latent_streams(zs: np.ndarray) -> list[tuple[str, np.ndarray]]:
    streams = []
    for label, th in [("zero", 0.0), ("mean", float(zs.mean())), ("median", float(np.median(zs)))]:
        b = (zs > th).astype(np.uint8)
        streams.append((f"latent:tmajor>{label}", b.reshape(-1)))
        streams.append((f"latent:dmajor>{label}", b.T.reshape(-1)))
    for d in range(zs.shape[1]):
        streams.extend(numeric_streams(f"latent:dim{d}", zs[:, d]))
    return streams


def save_montage(model: dict, zs: np.ndarray, path: Path, scale: int = 3, binary: bool = False) -> None:
    imgs = decode(model, zs)
    cols = 12
    rows = (len(imgs) + cols - 1) // cols
    if binary:
        canvas = np.zeros((rows * 56, cols * 56), dtype=np.uint8)
    else:
        canvas = np.zeros((rows * 56, cols * 56, 3), dtype=np.uint8)
    for i, img in enumerate(imgs):
        r, c = divmod(i, cols)
        if binary:
            lum = img.mean(axis=-1)
            tile = ((lum > lum.mean()) * 255).astype(np.uint8)
        else:
            tile = np.rint(np.clip(img, 0, 1) * 255).astype(np.uint8)
        canvas[r * 56 : (r + 1) * 56, c * 56 : (c + 1) * 56] = tile
    Image.fromarray(canvas).resize((canvas.shape[1] * scale, canvas.shape[0] * scale), Image.Resampling.NEAREST).save(path)


def softmax_segments(logits: np.ndarray, total: int) -> list[int]:
    probs = np.exp(logits - logits.max())
    probs /= probs.sum()
    raw = probs * total
    base = np.floor(raw).astype(int)
    for idx in np.argsort(-(raw - base))[: int(total - base.sum())]:
        base[idx] += 1
    return base.tolist()


def mode_schedules(model: dict, steps: int) -> list[tuple[str, list[int]]]:
    logits = model["rssm"]["mode_logits"]
    seg5 = softmax_segments(logits, steps)
    patterns = {
        "avg": [8] * steps,
        "const0": [0] * steps,
        "const1": [1] * steps,
        "const2": [2] * steps,
        "const3": [3] * steps,
        "const4": [4] * steps,
        "const5": [5] * steps,
        "const6": [6] * steps,
        "const7": [7] * steps,
        "seg01234": list(itertools.chain.from_iterable([[i] * n for i, n in enumerate(seg5)])),
        "seg43210": list(itertools.chain.from_iterable([[4 - i] * n for i, n in enumerate(seg5)])),
        "seg_avg_alt": list(itertools.chain.from_iterable([[m] * n for m, n in zip([0, 8, 1, 8, 2], seg5)])),
    }
    return list(patterns.items())


def action_schedules(steps: int) -> list[tuple[str, list[int]]]:
    policy = [int(c) for c in "222215222212312212022225211202222220521122252112022222222222205222022"]
    return [
        ("forward", [2] * steps),
        ("toggle_forward", [5] + [2] * (steps - 1)),
        ("policy_repeat", [policy[i % len(policy)] for i in range(steps)]),
        ("policy_then_forward", (policy + [2] * steps)[:steps]),
    ]


def seed_latents(model: dict) -> list[tuple[str, np.ndarray]]:
    logits = model["rssm"]["mode_logits"].astype(np.float32)
    seeds = [
        ("mode_logits_tail", world_encoder(model, logits[1:5])),
        ("zeros_feat", world_encoder(model, np.zeros(4, dtype=np.float32))),
        ("ones_feat", world_encoder(model, np.ones(4, dtype=np.float32))),
        ("half_feat", world_encoder(model, np.full(4, 0.5, dtype=np.float32))),
        ("zero_latent", np.zeros(64, dtype=np.float32)),
    ]
    return seeds


def search(args: argparse.Namespace) -> int:
    model = load_model(args.model_dir)
    out_dir = args.out_dir
    out_dir.mkdir(parents=True, exist_ok=True)
    tried = 0
    for zname, z0 in seed_latents(model):
        for aname, actions in action_schedules(args.steps):
            for mname, modes in mode_schedules(model, args.steps):
                label = f"{zname}/{aname}/{mname}"
                zs = rollout(model, z0, actions, modes)
                if args.save_core and zname == "mode_logits_tail" and aname == "forward":
                    save_montage(model, zs, out_dir / f"{label.replace('/', '_')}.png")
                    save_montage(model, zs, out_dir / f"{label.replace('/', '_')}_binary.png", binary=True)
                streams: list[tuple[str, np.ndarray]] = []
                for h in ["reward", "value", "continue"]:
                    streams.extend(numeric_streams(f"{label}:{h}", scalar_head(model, h, zs)))
                streams.extend(latent_streams(zs))
                streams.extend(image_streams(model, zs))
                for s_label, bits in streams:
                    tried += 1
                    found = scan_bits(bits, s_label)
                    if found:
                        return 0
                print("searched", label, "streams", tried, flush=True)
    print("no verified flag found; streams", tried)
    return 1


def inspect(args: argparse.Namespace) -> int:
    model = load_model(args.model_dir)
    print("mode_logits", model["rssm"]["mode_logits"].tolist())
    print("softmax_segments", softmax_segments(model["rssm"]["mode_logits"], args.steps))
    z0 = world_encoder(model, model["rssm"]["mode_logits"][1:5].astype(np.float32))
    for mname, modes in mode_schedules(model, args.steps):
        zs = rollout(model, z0, [2] * args.steps, modes)
        rew = scalar_head(model, "reward", zs)
        val = scalar_head(model, "value", zs)
        cont = scalar_head(model, "continue", zs)
        print(mname, "reward", float(rew.min()), float(rew.max()), "value", float(val.min()), float(val.max()), "continue", float(cont.min()), float(cont.max()))
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--model-dir", type=Path, default=Path("model"))
    ap.add_argument("--out-dir", type=Path, default=Path("dream_outputs"))
    ap.add_argument("--steps", type=int, default=96)
    ap.add_argument("--save-core", action="store_true")
    ap.add_argument("--inspect", action="store_true")
    args = ap.parse_args()
    if args.inspect:
        return inspect(args)
    return search(args)


if __name__ == "__main__":
    raise SystemExit(main())
