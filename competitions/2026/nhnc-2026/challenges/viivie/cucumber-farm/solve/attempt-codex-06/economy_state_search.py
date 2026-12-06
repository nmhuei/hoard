#!/usr/bin/env python3
import argparse
import json
import math
from pathlib import Path


ATTEMPT_DIR = Path(__file__).resolve().parent
CHALLENGE_DIR = ATTEMPT_DIR.parents[1]
CATALOG_PATH = CHALLENGE_DIR / "handout" / "captured-live" / "api_state.json"
FLAG_COST = 99999999999999999999.0


def load_catalog():
    return json.loads(CATALOG_PATH.read_text(encoding="utf-8"))


def cost(base, scale, count):
    try:
        return float(base) * (float(scale) ** int(count))
    except OverflowError:
        return math.inf


def badge_multiplier(level, boost):
    return 1.0 + int(level) * float(boost)


class Sim:
    def __init__(self, catalog):
        self.catalog = catalog
        self.cucumbers = 0.0
        self.total = 0.0
        self.clicks = 0
        self.upgrades = {}
        self.badges = {}
        self.per_click = 1.0
        self.cps = 0.0
        self.recompute()

    def clone(self):
        other = Sim(self.catalog)
        other.cucumbers = self.cucumbers
        other.total = self.total
        other.clicks = self.clicks
        other.upgrades = dict(self.upgrades)
        other.badges = dict(self.badges)
        other.per_click = self.per_click
        other.cps = self.cps
        return other

    def recompute(self):
        per_click = 1.0
        cps = 0.0
        for up in self.catalog["upgrades"]:
            count = self.upgrades.get(up["id"], 0)
            if count <= 0:
                continue
            mult = 1.0
            for badge in self.catalog["badges"]:
                if badge["targetUpgrade"] == up["id"]:
                    mult = badge_multiplier(self.badges.get(badge["id"], 0), badge["boostPerLevel"])
                    break
            per_click += count * float(up.get("perClick") or 0) * mult
            cps += count * float(up.get("cps") or 0) * mult
        self.per_click = per_click
        self.cps = cps

    def unlocked(self, up):
        req = up.get("requiredBadge")
        return not req or self.badges.get(req, 0) > 0

    def gain(self, amount):
        if amount <= 0:
            return
        self.cucumbers += amount
        self.total += amount

    def event_reset_cycle(self, wait_seconds):
        # Optimistic documented-endpoint cycle:
        # trigger cat-keyboard (+40 clicks), trigger boom+rain, wait, save, load same save
        # to reset event cooldowns while keeping gained state.
        cat_gain = 40.0 * self.per_click
        event_gain = self.cps * 20.0 * wait_seconds
        self.clicks += 40
        self.gain(cat_gain + event_gain)
        return cat_gain + event_gain

    def welcome(self):
        self.gain(10000.0)

    def options(self, horizon_seconds):
        gain_rate = max(self.per_click * 40.0 + self.cps * 20.0 * horizon_seconds, 1.0)
        opts = []
        for up in self.catalog["upgrades"]:
            if not self.unlocked(up):
                continue
            count = self.upgrades.get(up["id"], 0)
            c = cost(up["baseCost"], up["scale"], count)
            if c > self.cucumbers or not math.isfinite(c):
                continue
            mult = 1.0
            for badge in self.catalog["badges"]:
                if badge["targetUpgrade"] == up["id"]:
                    mult = badge_multiplier(self.badges.get(badge["id"], 0), badge["boostPerLevel"])
                    break
            d_click = float(up.get("perClick") or 0) * mult
            d_cps = float(up.get("cps") or 0) * mult
            marginal = 40.0 * d_click + 20.0 * horizon_seconds * d_cps
            payback = c / max(marginal, 1e-9)
            opts.append((payback, -marginal, c, "upgrade", up["id"]))
        for badge in self.catalog["badges"]:
            level = self.badges.get(badge["id"], 0)
            c = cost(badge["cost"], badge["scale"], level)
            if c > self.cucumbers or not math.isfinite(c):
                continue
            target = badge["targetUpgrade"]
            target_up = next((u for u in self.catalog["upgrades"] if u["id"] == target), None)
            target_count = self.upgrades.get(target, 0)
            unlock_bonus = 0.0
            if level == 0 and target_up:
                unlock_bonus = 40.0 * float(target_up.get("perClick") or 0) + 20.0 * horizon_seconds * float(target_up.get("cps") or 0)
            boost = target_count * float(badge.get("boostPerLevel") or 0)
            target_per_click = float(target_up.get("perClick") or 0) if target_up else 0.0
            target_cps = float(target_up.get("cps") or 0) if target_up else 0.0
            marginal = unlock_bonus + boost * (40.0 * target_per_click + 20.0 * horizon_seconds * target_cps)
            payback = c / max(marginal, 1e-9)
            opts.append((payback, -marginal, c, "badge", badge["id"]))
        opts.sort()
        return opts

    def buy_best_until_stalled(self, horizon_seconds, max_buys):
        buys = []
        for _ in range(max_buys):
            opts = self.options(horizon_seconds)
            if not opts:
                break
            payback, neg_marginal, c, kind, item_id = opts[0]
            self.cucumbers -= c
            if kind == "upgrade":
                self.upgrades[item_id] = self.upgrades.get(item_id, 0) + 1
            else:
                self.badges[item_id] = self.badges.get(item_id, 0) + 1
            self.recompute()
            buys.append({"kind": kind, "id": item_id, "cost": c, "payback_cycles": payback})
        return buys

    def summary(self):
        return {
            "cucumbers": self.cucumbers,
            "totalHarvested": self.total,
            "totalClicks": self.clicks,
            "perClick": self.per_click,
            "cps": self.cps,
            "totalUpgrades": sum(self.upgrades.values()),
            "totalBadgeLevels": sum(self.badges.values()),
            "top_upgrades": sorted(self.upgrades.items(), key=lambda kv: (-kv[1], kv[0]))[:12],
            "top_badges": sorted(self.badges.items(), key=lambda kv: (-kv[1], kv[0]))[:12],
        }


def simulate(catalog, cycles, wait_seconds, buy_passes, checkpoint_every):
    sim = Sim(catalog)
    sim.welcome()
    sim.buy_best_until_stalled(wait_seconds, buy_passes)
    checkpoints = [{"cycle": 0, **sim.summary()}]
    hit = None
    for cycle in range(1, cycles + 1):
        sim.event_reset_cycle(wait_seconds)
        sim.buy_best_until_stalled(wait_seconds, buy_passes)
        if sim.cucumbers >= FLAG_COST and hit is None:
            hit = {"cycle": cycle, **sim.summary()}
            break
        if checkpoint_every and cycle % checkpoint_every == 0:
            checkpoints.append({"cycle": cycle, **sim.summary()})
    return {
        "wait_seconds": wait_seconds,
        "cycles_requested": cycles,
        "hit": hit,
        "final": sim.summary(),
        "checkpoints": checkpoints,
    }


def main():
    ap = argparse.ArgumentParser(description="Optimistic economy/state-machine route search.")
    ap.add_argument("--cycles", type=int, default=250000)
    ap.add_argument("--waits", default="0,0.05,0.25,1,5,30")
    ap.add_argument("--buy-passes", type=int, default=200)
    ap.add_argument("--checkpoint-every", type=int, default=25000)
    ap.add_argument("--out", default=str(ATTEMPT_DIR / "economy-state-search.json"))
    args = ap.parse_args()
    catalog = load_catalog()
    waits = [float(item) for item in args.waits.split(",") if item.strip()]
    results = [simulate(catalog, args.cycles, wait, args.buy_passes, args.checkpoint_every) for wait in waits]
    report = {
        "catalog": str(CATALOG_PATH),
        "flag_cost": FLAG_COST,
        "assumption": "optimistic documented-endpoint loop: WELCOME once, repeated cat-keyboard plus boom/rain wait, save/load reset, best-payback purchases",
        "results": results,
    }
    Path(args.out).write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({
        "out": args.out,
        "hits": [r["hit"] for r in results if r["hit"]],
        "finals": [{"wait_seconds": r["wait_seconds"], **r["final"]} for r in results],
    }, ensure_ascii=False, indent=2))
    return 0 if any(r["hit"] for r in results) else 2


if __name__ == "__main__":
    raise SystemExit(main())
