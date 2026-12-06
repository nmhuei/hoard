#!/usr/bin/env python3
import argparse
import json
import math
from copy import deepcopy
from pathlib import Path


ATTEMPT_DIR = Path(__file__).resolve().parent
CHALLENGE_DIR = ATTEMPT_DIR.parents[1]
CATALOG_PATH = CHALLENGE_DIR / "handout" / "captured-live" / "api_state.json"
FLAG_COST = float(99999999999999999999)
MAX_FLOAT = 1.7976931348623157e308


def load_catalog():
    return json.loads(CATALOG_PATH.read_text(encoding="utf-8"))


def cost(base, scale, count):
    return float(base) * (float(scale) ** int(count))


def badge_multiplier(level, boost):
    return 1.0 + float(level) * float(boost)


def recompute(state, catalog):
    total_per_click = 1.0
    total_cps = 0.0
    for up in catalog["upgrades"]:
        count = state["upgrades"].get(up["id"], 0)
        if count <= 0:
            continue
        mult = 1.0
        for badge in catalog["badges"]:
            if badge["targetUpgrade"] == up["id"]:
                mult = badge_multiplier(state["badges"].get(badge["id"], 0), badge["boostPerLevel"])
                break
        total_per_click += count * float(up.get("perClick") or 0) * mult
        total_cps += count * float(up.get("cps") or 0) * mult
    state["perClick"] = total_per_click
    state["cps"] = total_cps
    state["totalUpgrades"] = sum(state["upgrades"].values())
    state["totalBadgeLevels"] = sum(state["badges"].values())


def is_unlocked(up, state):
    req = up.get("requiredBadge")
    return not req or state["badges"].get(req, 0) > 0


def greedy_buy(catalog, start_cucumbers=10000.0, max_steps=200):
    state = {
        "cucumbers": float(start_cucumbers),
        "upgrades": {},
        "badges": {},
        "perClick": 1.0,
        "cps": 0.0,
        "totalUpgrades": 0,
        "totalBadgeLevels": 0,
    }
    log = []
    recompute(state, catalog)
    for step in range(max_steps):
        candidates = []
        for up in catalog["upgrades"]:
            if not is_unlocked(up, state):
                continue
            count = state["upgrades"].get(up["id"], 0)
            c = cost(up["baseCost"], up["scale"], count)
            if c > state["cucumbers"]:
                continue
            mult = 1.0
            for badge in catalog["badges"]:
                if badge["targetUpgrade"] == up["id"]:
                    mult = badge_multiplier(state["badges"].get(badge["id"], 0), badge["boostPerLevel"])
                    break
            cps_gain = float(up.get("cps") or 0) * mult
            click_gain = float(up.get("perClick") or 0) * mult
            score = cps_gain * 50.0 + click_gain
            candidates.append(("upgrade", up["id"], c, score, cps_gain, click_gain))
        for badge in catalog["badges"]:
            level = state["badges"].get(badge["id"], 0)
            c = cost(badge["cost"], badge["scale"], level)
            if c > state["cucumbers"]:
                continue
            target_owned = state["upgrades"].get(badge["targetUpgrade"], 0)
            unlock_value = 40.0 if level == 0 else 0.0
            boost_value = target_owned * float(badge["boostPerLevel"]) * 50.0
            candidates.append(("badge", badge["id"], c, unlock_value + boost_value, 0.0, 0.0))
        if not candidates:
            break
        candidates.sort(key=lambda row: (-row[3], row[2]))
        kind, item_id, c, score, cps_gain, click_gain = candidates[0]
        state["cucumbers"] -= c
        if kind == "upgrade":
            state["upgrades"][item_id] = state["upgrades"].get(item_id, 0) + 1
        else:
            state["badges"][item_id] = state["badges"].get(item_id, 0) + 1
        recompute(state, catalog)
        log.append({
            "step": step,
            "kind": kind,
            "id": item_id,
            "cost": c,
            "score": score,
            "cucumbers_after": state["cucumbers"],
            "cps_after": state["cps"],
            "perClick_after": state["perClick"],
        })
    return state, log


def cycles_needed(base_cps, multiplier, wait_seconds, target):
    if base_cps <= 0:
        return None
    first_credit = base_cps * wait_seconds
    if first_credit >= target:
        return 0
    return math.ceil(math.log(target / first_credit, multiplier))


def main():
    parser = argparse.ArgumentParser(description="Offline math model for the float affordability lane.")
    parser.add_argument("--wait", type=float, default=3.0)
    parser.add_argument("--max-steps", type=int, default=200)
    parser.add_argument("--out", default=str(ATTEMPT_DIR / "float-lane-model.json"))
    args = parser.parse_args()

    catalog = load_catalog()
    state, buy_log = greedy_buy(catalog, start_cucumbers=10000.0, max_steps=args.max_steps)
    events = {e["id"]: e for e in catalog["eventControl"]["events"]}
    boom = float(events["boom"]["effect"]["multiplier"])
    rain = float(events["rain"]["effect"]["multiplier"])
    compound = boom * rain
    base_cps = state["cps"]
    target_balance_cycles = cycles_needed(base_cps, compound, args.wait, FLAG_COST)
    overflow_cycles = cycles_needed(base_cps, compound, args.wait, MAX_FLOAT)
    model = {
        "catalog": str(CATALOG_PATH),
        "start_cucumbers_after_WELCOME": 10000.0,
        "greedy_steps": len(buy_log),
        "greedy_final_state": state,
        "last_20_buys": buy_log[-20:],
        "flag_cost_as_float": FLAG_COST,
        "max_float": MAX_FLOAT,
        "boom_multiplier": boom,
        "rain_multiplier": rain,
        "compound_multiplier_if_persisted": compound,
        "wait_seconds": args.wait,
        "cycles_to_flag_credit_if_stored_cps_multiplies_each_cycle": target_balance_cycles,
        "cycles_to_float_overflow_if_stored_cps_multiplies_each_cycle": overflow_cycles,
        "request_shape_if_bug_exists": [
            "GET /api/state",
            "POST /api/redeem-code {code: WELCOME}",
            "buy affordable CPS upgrades/badges until cps > 0",
            "repeat: POST /api/trigger-event {id: boom}; POST /api/trigger-event {id: rain}; POST /api/save; sleep; POST /api/load same blob",
            "tell: loaded state.cps or next offline credit grows by about 20x per cycle, not just elapsed-time cps",
            "finish: when state.cucumbers is Infinity/NaN, POST /api/buy-consumable {id: flag-cucumber}",
        ],
        "negative_tells": [
            "activeEvents disappear after /api/load and state.cps returns to the base value",
            "replaying the same signed blob returns base+elapsed credit only, not cumulative credit",
            "flag-cucumber buy returns the normal insufficient-cucumber error with no flag/revealFlag field",
        ],
    }
    Path(args.out).write_text(json.dumps(model, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(model, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
