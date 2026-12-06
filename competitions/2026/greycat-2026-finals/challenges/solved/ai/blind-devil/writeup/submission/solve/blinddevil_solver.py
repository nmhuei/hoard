#!/usr/bin/env python3
from __future__ import annotations

import argparse
import gc
import hashlib
import pickle
import random
import re
import socket
import sys
import time
from array import array
from bisect import bisect_left
from collections import deque
from heapq import merge
from itertools import permutations, product
from pathlib import Path

try:
    import numpy as np  # type: ignore
except Exception:  # pragma: no cover - optional accelerator
    np = None

from rubikscube.core import (  # type: ignore
    ALL_MOVES,
    CORNER_COLORS,
    CubeState,
    FACE_COLORS,
    MOVE_ORIENTATION_TRANSITIONS,
    MOVE_SOURCE_POSITIONS,
    POSITION_COLOR_TABLE,
    _SOLVED_FACE_SLOTS,
    _observe_solved_faces_code_state,
    apply_move,
    generate_shuffle_moves,
    invert_move,
    shuffled_state,
)

ATTEMPT_DIR = Path(__file__).resolve().parent
CHALLENGE_DIR = ATTEMPT_DIR.parents[1]
CACHE = ATTEMPT_DIR / "blinddevil_cache.pkl"
PRIOR_CACHE = ATTEMPT_DIR.parent / "attempt-codex-01" / "blinddevil_cache.pkl"
NEAR_DEPTH = 8
FRONT_DEPTH = 6
DEFAULT_PROBE_CHUNK = 44
DEFAULT_MAX_PROBE = 4096
DEFAULT_MAX_ADAPTIVE = 20
DEFAULT_TARGET_CANDIDATES = 500
DEFAULT_START_ADAPTIVE_CANDIDATES = 5000
DEFAULT_MAX_CANDIDATES_TO_SOLVE = 5000
DEFAULT_PROBE_SEED = 20260287
DEFAULT_PREFILTER_POSITIVES = 4
DEFAULT_ADAPTIVE_SAMPLE = 20000
DEFAULT_SAMPLE_REBUILD = 200000

ORI_BASE = 3**8
STATE_COUNT = 40320 * ORI_BASE
MOVE_NAMES = tuple(ALL_MOVES)
MOVE_INDEX = {m: i for i, m in enumerate(MOVE_NAMES)}
INV_MOVE_INDEX = tuple(MOVE_INDEX[invert_move(m)] for m in MOVE_NAMES)
COLOR_INDEX = {color: i for i, color in enumerate(FACE_COLORS.values())}


def rank_perm(perm: tuple[int, ...]) -> int:
    rank = 0
    remaining = list(range(8))
    facts = (1, 1, 2, 6, 24, 120, 720, 5040, 40320)
    for i, value in enumerate(perm):
        digit = remaining.index(value)
        rank += digit * facts[8 - i - 1]
        del remaining[digit]
    return rank


def unrank_perm(rank: int) -> tuple[int, ...]:
    facts = (1, 1, 2, 6, 24, 120, 720, 5040, 40320)
    remaining = list(range(8))
    out: list[int] = []
    for factor in range(7, -1, -1):
        digit, rank = divmod(rank, facts[factor])
        out.append(remaining.pop(digit))
    return tuple(out)


def rank_ori(ori: tuple[int, ...]) -> int:
    out = 0
    for v in ori:
        out = out * 3 + v
    return out


def unrank_ori(rank: int) -> tuple[int, ...]:
    out = [0] * 8
    for i in range(7, -1, -1):
        rank, out[i] = divmod(rank, 3)
    return tuple(out)


ORIENTATION_INVARIANT_WEIGHTS = (1, 2, 1, 2, 2, 1, 2, 1)
ORI_REACHABLE_RESIDUE = tuple(
    sum(weight * value for weight, value in zip(ORIENTATION_INVARIANT_WEIGHTS, unrank_ori(i), strict=True)) % 3
    for i in range(ORI_BASE)
)


def pack(pr: int, orank: int) -> int:
    return pr * ORI_BASE + orank


def unpack(state: int) -> tuple[int, int]:
    return divmod(state, ORI_BASE)


def build_tables() -> tuple[list[array], list[array]]:
    perm_next: list[array] = []
    ori_next: list[array] = []

    perms = [unrank_perm(i) for i in range(40320)]
    perm_rank = {p: i for i, p in enumerate(perms)}
    oris = [unrank_ori(i) for i in range(ORI_BASE)]

    for move in MOVE_NAMES:
        src = MOVE_SOURCE_POSITIONS[move]
        trans = MOVE_ORIENTATION_TRANSITIONS[move]

        pn = array("H")
        for perm in perms:
            pn.append(perm_rank[tuple(perm[src[pos]] for pos in range(8))])
        perm_next.append(pn)

        on = array("H")
        for ori in oris:
            on.append(rank_ori(tuple(trans[pos][ori[src[pos]]] for pos in range(8))))
        ori_next.append(on)

    return perm_next, ori_next


def move_state(state: int, mi: int, perm_next: list[array], ori_next: list[array]) -> int:
    pr, orank = unpack(state)
    return pack(perm_next[mi][pr], ori_next[mi][orank])


def compile_sequence(seq: tuple[int, ...], perm_next: list[array], ori_next: list[array]) -> tuple[array, array]:
    if np is not None:
        pmap_np = np.arange(40320, dtype=np.uint16)
        omap_np = np.arange(ORI_BASE, dtype=np.uint16)
        for mi in seq:
            pmap_np = np.frombuffer(perm_next[mi], dtype=np.uint16)[pmap_np]
            omap_np = np.frombuffer(ori_next[mi], dtype=np.uint16)[omap_np]
        return pmap_np, omap_np
    pmap = array("H", range(40320))
    omap = array("H", range(ORI_BASE))
    for mi in seq:
        pn = perm_next[mi]
        on = ori_next[mi]
        pmap = array("H", [pn[p] for p in pmap])
        omap = array("H", [on[o] for o in omap])
    return pmap, omap


def compile_prefix_positions(
    probe: list[int] | tuple[int, ...],
    positions: list[int] | tuple[int, ...],
    perm_next: list[array],
    ori_next: list[array],
) -> dict[int, tuple[array, array]]:
    if np is not None:
        wanted = sorted(set(positions))
        out_np: dict[int, tuple[array, array]] = {}
        if not wanted:
            return out_np
        pmap_np = np.arange(40320, dtype=np.uint16)
        omap_np = np.arange(ORI_BASE, dtype=np.uint16)
        wi = 0
        if wanted[wi] == 0:
            out_np[0] = (pmap_np.copy(), omap_np.copy())
            wi += 1
        for step, mi in enumerate(probe, start=1):
            pmap_np = np.frombuffer(perm_next[mi], dtype=np.uint16)[pmap_np]
            omap_np = np.frombuffer(ori_next[mi], dtype=np.uint16)[omap_np]
            while wi < len(wanted) and wanted[wi] == step:
                out_np[step] = (pmap_np.copy(), omap_np.copy())
                wi += 1
            if wi >= len(wanted):
                break
        return out_np

    wanted = sorted(set(positions))
    out: dict[int, tuple[array, array]] = {}
    if not wanted:
        return out
    pmap = array("H", range(40320))
    omap = array("H", range(ORI_BASE))
    wi = 0
    if wanted[wi] == 0:
        out[0] = (array("H", pmap), array("H", omap))
        wi += 1
    for step, mi in enumerate(probe, start=1):
        pn = perm_next[mi]
        on = ori_next[mi]
        pmap = array("H", [pn[p] for p in pmap])
        omap = array("H", [on[o] for o in omap])
        while wi < len(wanted) and wanted[wi] == step:
            out[step] = (array("H", pmap), array("H", omap))
            wi += 1
        if wi >= len(wanted):
            break
    return out


def apply_compiled(state: int, compiled: tuple[array, array]) -> int:
    pr, orank = unpack(state)
    pmap, omap = compiled
    return pack(pmap[pr], omap[orank])


def apply_compiled_many(states, compiled: tuple[array, array]):
    pmap, omap = compiled
    return (
        np.asarray(pmap, dtype=np.uint16)[states // ORI_BASE].astype(np.uint32) * ORI_BASE
        + np.asarray(omap, dtype=np.uint16)[states % ORI_BASE].astype(np.uint32)
    )


def apply_indices(state: int, moves: list[int] | tuple[int, ...], perm_next: list[array], ori_next: list[array]) -> int:
    for mi in moves:
        state = move_state(state, mi, perm_next, ori_next)
    return state


def inverse_indices(moves: list[int] | tuple[int, ...]) -> list[int]:
    return [INV_MOVE_INDEX[mi] for mi in reversed(moves)]


def obs_code(state: int) -> int:
    pr, orank = unpack(state)
    perm = unrank_perm(pr)
    ori = unrank_ori(orank)
    code = 0
    for face, slots in _SOLVED_FACE_SLOTS.items():
        colors = []
        for position, slot in slots:
            cubie = perm[position]
            colors.append(POSITION_COLOR_TABLE[cubie][position][ori[position]][slot])
        first = colors[0]
        if all(color == first for color in colors):
            code |= 1 << COLOR_INDEX[first]
    return code


def ensure_fast_observations(data: dict) -> None:
    if "obs_code_dense" in data:
        if np is not None and "obs_code_np" not in data:
            data["obs_code_np"] = np.frombuffer(data["obs_code_dense"], dtype=np.uint8)
            data["perm_next_np"] = tuple(np.frombuffer(pn, dtype=np.uint16) for pn in data["perm_next"])
            data["ori_next_np"] = tuple(np.frombuffer(on, dtype=np.uint16) for on in data["ori_next"])
            data["reachable_ori_np"] = np.asarray(ORI_REACHABLE_RESIDUE, dtype=np.uint8) == 0
        return
    obs_code_dense = bytearray(STATE_COUNT)
    for code, states in data["nonzero"].items():
        for state in states:
            obs_code_dense[state] = code
    data["obs_code_dense"] = obs_code_dense
    if np is not None:
        data["obs_code_np"] = np.frombuffer(obs_code_dense, dtype=np.uint8)
        data["perm_next_np"] = tuple(np.frombuffer(pn, dtype=np.uint16) for pn in data["perm_next"])
        data["ori_next_np"] = tuple(np.frombuffer(on, dtype=np.uint16) for on in data["ori_next"])
        data["reachable_ori_np"] = np.asarray(ORI_REACHABLE_RESIDUE, dtype=np.uint8) == 0


def fast_obs_code(state: int, data: dict) -> int:
    obs_code_dense = data.get("obs_code_dense")
    if obs_code_dense is not None:
        return obs_code_dense[state]
    obs_code_by_state = data.get("obs_code_by_state")
    if obs_code_by_state is not None:
        return obs_code_by_state.get(state, 0)
    return obs_code(state)


def enumerate_nonzero_states() -> dict[int, array]:
    by_code_sets: dict[int, set[int]] = {i: set() for i in range(64)}

    orientation_for: dict[tuple[int, int, int, str], int] = {}
    for cubie in range(8):
        for pos in range(8):
            for ori in range(3):
                for slot in range(3):
                    color = POSITION_COLOR_TABLE[cubie][pos][ori][slot]
                    orientation_for[(cubie, pos, slot, color)] = ori

    all_cubies = set(range(8))
    for slots in _SOLVED_FACE_SLOTS.values():
        face_positions = tuple(pos for pos, _slot in slots)
        slot_by_pos = {pos: slot for pos, slot in slots}
        rest_positions = tuple(pos for pos in range(8) if pos not in face_positions)
        for color in FACE_COLORS.values():
            face_cubies = tuple(i for i, colors in enumerate(CORNER_COLORS) if color in colors)
            rest_cubies = tuple(sorted(all_cubies - set(face_cubies)))
            for face_perm in permutations(face_cubies):
                base_perm = [-1] * 8
                base_ori = [-1] * 8
                ok = True
                for pos, cubie in zip(face_positions, face_perm, strict=True):
                    key = (cubie, pos, slot_by_pos[pos], color)
                    if key not in orientation_for:
                        ok = False
                        break
                    base_perm[pos] = cubie
                    base_ori[pos] = orientation_for[key]
                if not ok:
                    continue
                for rest_perm in permutations(rest_cubies):
                    perm = base_perm[:]
                    for pos, cubie in zip(rest_positions, rest_perm, strict=True):
                        perm[pos] = cubie
                    pr = rank_perm(tuple(perm))
                    for rest_ori in product((0, 1, 2), repeat=4):
                        ori = base_ori[:]
                        for pos, value in zip(rest_positions, rest_ori, strict=True):
                            ori[pos] = value
                        state = pack(pr, rank_ori(tuple(ori)))
                        code = obs_code(state)
                        if code:
                            by_code_sets[code].add(state)

    return {code: array("I", sorted(states)) for code, states in by_code_sets.items() if states}


def build_solve_near(
    solved_states: array,
    perm_next: list[array],
    ori_next: list[array],
    depth_limit: int = 7,
) -> dict[int, bytes]:
    near: dict[int, bytes] = {}
    q: deque[int] = deque()
    for state in solved_states:
        if state not in near:
            near[state] = b""
            q.append(state)

    while q:
        state = q.popleft()
        path = near[state]
        if len(path) >= depth_limit:
            continue
        for mi in range(len(MOVE_NAMES)):
            pred = move_state(state, INV_MOVE_INDEX[mi], perm_next, ori_next)
            if pred not in near:
                near[pred] = bytes((mi,)) + path
                q.append(pred)
    return near


def load_or_build_cache() -> dict:
    cache_path = CACHE if CACHE.exists() else PRIOR_CACHE
    if cache_path.exists():
        print(f"[cache] loading {cache_path}", file=sys.stderr, flush=True)
        with cache_path.open("rb") as f:
            data = pickle.load(f)
        if "all_nonzero" not in data:
            data["all_nonzero"] = array("I", merge(*(states for states in data["nonzero"].values())))
        if data.get("near_depth") != NEAR_DEPTH:
            print(f"[cache] rebuilding solve table depth={NEAR_DEPTH}", file=sys.stderr, flush=True)
            data["near"] = build_solve_near(data["nonzero"].get(63, array("I")), data["perm_next"], data["ori_next"], depth_limit=NEAR_DEPTH)
            data["near_depth"] = NEAR_DEPTH
            tmp = CACHE.with_suffix(".tmp")
            with tmp.open("wb") as f:
                pickle.dump(data, f, protocol=pickle.HIGHEST_PROTOCOL)
            tmp.replace(CACHE)
        return data

    print("[cache] building transition tables", file=sys.stderr, flush=True)
    perm_next, ori_next = build_tables()
    print("[cache] enumerating nonzero observation states", file=sys.stderr, flush=True)
    nonzero = enumerate_nonzero_states()
    print(
        "[cache] nonzero counts "
        + " ".join(f"{code}:{len(states)}" for code, states in sorted(nonzero.items())),
        file=sys.stderr,
        flush=True,
    )
    print(f"[cache] building depth-{NEAR_DEPTH} solve table", file=sys.stderr, flush=True)
    near = build_solve_near(nonzero.get(63, array("I")), perm_next, ori_next, depth_limit=NEAR_DEPTH)
    print(f"[cache] near_solved={len(near)}", file=sys.stderr, flush=True)

    all_nonzero = array("I", merge(*(states for states in nonzero.values())))
    data = {
        "perm_next": perm_next,
        "ori_next": ori_next,
        "nonzero": nonzero,
        "all_nonzero": all_nonzero,
        "near": near,
        "near_depth": NEAR_DEPTH,
    }
    tmp = CACHE.with_suffix(".tmp")
    with tmp.open("wb") as f:
        pickle.dump(data, f, protocol=pickle.HIGHEST_PROTOCOL)
    tmp.replace(CACHE)
    return data


def random_probe(length: int, seed: int) -> list[int]:
    rng = random.Random(seed)
    out: list[int] = []
    last = None
    for _ in range(length):
        choices = list(range(len(MOVE_NAMES)))
        if last is not None:
            choices = [mi for mi in choices if mi != INV_MOVE_INDEX[last]]
        mi = rng.choice(choices)
        out.append(mi)
        last = mi
    return out


def reachable_oranks(data: dict) -> array:
    cached = data.get("reachable_oranks")
    if cached is not None:
        return cached
    out = array("H", (i for i, residue in enumerate(ORI_REACHABLE_RESIDUE) if residue == 0))
    data["reachable_oranks"] = out
    return out


def sample_states_for_trace(
    trace: list[int],
    probe: list[int],
    data: dict,
    *,
    want: int,
    max_draws: int,
    rng: random.Random,
) -> list[int]:
    perm_next = data["perm_next"]
    ori_next = data["ori_next"]
    oranks = reachable_oranks(data)
    out: list[int] = []
    seen: set[int] = set()
    draws = 0
    while len(out) < want and draws < max_draws:
        draws += 1
        state = pack(rng.randrange(40320), oranks[rng.randrange(len(oranks))])
        cur = state
        if fast_obs_code(cur, data) != trace[0]:
            continue
        ok = True
        for mi, code in zip(probe, trace[1:], strict=True):
            cur = move_state(cur, mi, perm_next, ori_next)
            if fast_obs_code(cur, data) != code:
                ok = False
                break
        if ok and cur not in seen:
            seen.add(cur)
            out.append(cur)
    return out


def best_sample_observation_move(sample_currents: list[int], data: dict, last_move: int | None = None) -> tuple[int, dict[int, int]]:
    perm_next = data["perm_next"]
    ori_next = data["ori_next"]
    best_mi = 0
    best_counts: dict[int, int] = {}
    best_score: tuple[int, int, int, int] | None = None
    for mi in range(len(MOVE_NAMES)):
        if last_move is not None and mi == INV_MOVE_INDEX[last_move]:
            continue
        counts: dict[int, int] = {}
        for state in sample_currents:
            code = fast_obs_code(move_state(state, mi, perm_next, ori_next), data)
            counts[code] = counts.get(code, 0) + 1
        if not counts:
            continue
        worst = max(counts.values())
        expected_num = sum(count * count for count in counts.values())
        zero = counts.get(0, 0)
        positive = len(sample_currents) - zero
        # Before exact identification exists, progress is dominated by getting
        # nonzero masked observations; a balanced all-zero branch is not useful.
        score = (zero, worst, expected_num, -positive)
        if best_score is None or score < best_score:
            best_score = score
            best_mi = mi
            best_counts = counts
    return best_mi, best_counts


def best_sample_split_move(sample_currents: list[int], data: dict, last_move: int | None = None) -> tuple[int, dict[int, int]]:
    perm_next = data["perm_next"]
    ori_next = data["ori_next"]
    best_mi = 0
    best_counts: dict[int, int] = {}
    best_score: tuple[int, int, int] | None = None
    for mi in range(len(MOVE_NAMES)):
        if last_move is not None and mi == INV_MOVE_INDEX[last_move]:
            continue
        counts: dict[int, int] = {}
        for state in sample_currents:
            code = fast_obs_code(move_state(state, mi, perm_next, ori_next), data)
            counts[code] = counts.get(code, 0) + 1
        if not counts:
            continue
        expected_num = sum(count * count for count in counts.values())
        worst = max(counts.values())
        positive = len(sample_currents) - counts.get(0, 0)
        score = (expected_num, worst, -positive)
        if best_score is None or score < best_score:
            best_score = score
            best_mi = mi
            best_counts = counts
    return best_mi, best_counts


def split_sample_by_observation(sample_currents: list[int], mi: int, observed: int, data: dict) -> list[int]:
    perm_next = data["perm_next"]
    ori_next = data["ori_next"]
    out: list[int] = []
    for state in sample_currents:
        nxt = move_state(state, mi, perm_next, ori_next)
        if fast_obs_code(nxt, data) == observed:
            out.append(nxt)
    return out


def build_zero_path_sample_chunk(
    sample_currents: list[int],
    data: dict,
    *,
    length: int,
    last_move: int | None,
) -> tuple[list[int], list[int]]:
    chunk: list[int] = []
    sample = sample_currents
    for _ in range(length):
        if not sample:
            break
        mi, counts = best_sample_observation_move(sample, data, last_move)
        chunk.append(mi)
        last_move = mi
        if counts.get(0, 0) == len(sample):
            sample = split_sample_by_observation(sample, mi, 0, data)
        else:
            sample = split_sample_by_observation(sample, mi, 0, data)
    return chunk, sample


def trace_state(state: int, probe: list[int], perm_next: list[array], ori_next: list[array]) -> list[int]:
    trace = [obs_code(state)]
    for mi in probe:
        state = move_state(state, mi, perm_next, ori_next)
        trace.append(obs_code(state))
    return trace


def identify_current(trace: list[int], probe: list[int], data: dict, prefilter_positives: int = DEFAULT_PREFILTER_POSITIVES) -> list[int]:
    if np is not None and "obs_code_np" in data:
        return identify_current_numpy(trace, probe, data, prefilter_positives=prefilter_positives)

    perm_next = data["perm_next"]
    ori_next = data["ori_next"]
    nonzero = data["nonzero"]
    all_nonzero = data["all_nonzero"]
    obs_code_dense = data.get("obs_code_dense")

    def has_exact_code(code: int, state: int) -> bool:
        if obs_code_dense is not None:
            return obs_code_dense[state] == code
        states = nonzero.get(code)
        if states is None:
            return False
        idx = bisect_left(states, state)
        return idx < len(states) and states[idx] == state

    def code_matches(expected: int, state: int) -> bool:
        if obs_code_dense is not None:
            return obs_code_dense[state] == expected
        if expected:
            return has_exact_code(expected, state)
        idx = bisect_left(all_nonzero, state)
        return idx >= len(all_nonzero) or all_nonzero[idx] != state

    positives = [(i, c) for i, c in enumerate(trace) if c]
    if not positives:
        return []

    anchor_i, anchor_c = min(positives, key=lambda item: len(nonzero.get(item[1], ())))
    anchor_states = nonzero.get(anchor_c)
    if not anchor_states:
        return []
    if len(positives) < 2 and len(anchor_states) > 5000:
        return []

    other_positives = [(i, c) for i, c in positives if i != anchor_i]
    if len(anchor_states) <= 5000:
        other_positives.sort(key=lambda item: (len(nonzero.get(item[1], ())) * max(1, abs(item[0] - anchor_i))))
    else:
        other_positives.sort(key=lambda item: abs(item[0] - anchor_i))
    survivors: list[tuple[int, int]] = []
    # If the anchor itself is rare, full trace verification is cheaper than compiling long segments.
    prefilter_limit = 0 if len(anchor_states) <= 5000 else min(prefilter_positives, len(other_positives))
    prefilter_positions = [pos for pos, _code in other_positives[:prefilter_limit]]
    prefix_maps = compile_prefix_positions(probe, prefilter_positions, perm_next, ori_next)
    anchor_to_initial = compile_sequence(tuple(inverse_indices(probe[:anchor_i])), perm_next, ori_next)
    for anchor_state in anchor_states:
        if not is_valid_reachable_state(anchor_state):
            continue
        initial = apply_compiled(anchor_state, anchor_to_initial)
        ok = True
        for pos, code in other_positives[:prefilter_limit]:
            state_at_pos = apply_compiled(initial, prefix_maps[pos])
            if not has_exact_code(code, state_at_pos):
                ok = False
                break
        if not ok:
            continue
        survivors.append((initial, anchor_state))

    currents: list[int] = []
    for initial, _anchor_state in survivors:
        state = initial
        if not code_matches(trace[0], state):
            continue
        ok = True
        for step, mi in enumerate(probe, start=1):
            state = move_state(state, mi, perm_next, ori_next)
            if not code_matches(trace[step], state):
                ok = False
                break
        if ok:
            currents.append(state)

    return sorted(set(currents))


def identify_current_numpy(
    trace: list[int],
    probe: list[int],
    data: dict,
    prefilter_positives: int = DEFAULT_PREFILTER_POSITIVES,
) -> list[int]:
    perm_next = data["perm_next"]
    ori_next = data["ori_next"]
    nonzero = data["nonzero"]
    obs = data["obs_code_np"]
    perm_next_np = data["perm_next_np"]
    ori_next_np = data["ori_next_np"]
    reachable_ori_np = data["reachable_ori_np"]

    positives = [(i, c) for i, c in enumerate(trace) if c]
    if not positives:
        return []

    anchor_i, anchor_c = min(positives, key=lambda item: len(nonzero.get(item[1], ())))
    anchor_states = nonzero.get(anchor_c)
    if not anchor_states:
        return []
    if len(positives) < 2 and len(anchor_states) > 5000:
        return []

    other_positives = [(i, c) for i, c in positives if i != anchor_i]
    if len(anchor_states) <= 5000:
        other_positives.sort(key=lambda item: (len(nonzero.get(item[1], ())) * max(1, abs(item[0] - anchor_i))))
    else:
        other_positives.sort(key=lambda item: abs(item[0] - anchor_i))

    prefilter_limit = 0 if len(anchor_states) <= 5000 else min(prefilter_positives, len(other_positives))
    prefilter_positions = [pos for pos, _code in other_positives[:prefilter_limit]]
    prefix_maps = compile_prefix_positions(probe, prefilter_positions, perm_next, ori_next)
    anchor_to_initial = compile_sequence(tuple(inverse_indices(probe[:anchor_i])), perm_next, ori_next)

    anchors = np.frombuffer(anchor_states, dtype=np.uint32)
    anchors = anchors[reachable_ori_np[anchors % ORI_BASE]]
    if anchors.size == 0:
        return []

    initials = apply_compiled_many(anchors, anchor_to_initial)
    keep = np.ones(initials.shape, dtype=bool)
    for pos, code in other_positives[:prefilter_limit]:
        idx = np.nonzero(keep)[0]
        if idx.size == 0:
            break
        state_at_pos = apply_compiled_many(initials[idx], prefix_maps[pos])
        keep[idx] = obs[state_at_pos] == code

    currents = initials[keep].copy()
    if currents.size == 0:
        return []

    keep = obs[currents] == trace[0]
    for step, mi in enumerate(probe, start=1):
        idx = np.nonzero(keep)[0]
        if idx.size == 0:
            break
        cur = currents[idx]
        currents[idx] = (
            perm_next_np[mi][cur // ORI_BASE].astype(np.uint32) * ORI_BASE
            + ori_next_np[mi][cur % ORI_BASE].astype(np.uint32)
        )
        keep[idx] = obs[currents[idx]] == trace[step]

    if not np.any(keep):
        return []
    return sorted({int(v) for v in currents[keep]})


def is_valid_reachable_state(state: int) -> bool:
    _pr, orank = unpack(state)
    return ORI_REACHABLE_RESIDUE[orank] == 0


def valid_candidates(candidates: list[int]) -> list[int]:
    return [state for state in candidates if is_valid_reachable_state(state)]


def best_observation_move(candidates: list[int], data: dict, last_move: int | None = None) -> tuple[int, dict[int, int]]:
    perm_next = data["perm_next"]
    ori_next = data["ori_next"]
    best_mi = 0
    best_counts: dict[int, int] = {}
    best_score: tuple[int, int, int] | None = None
    for mi in range(len(MOVE_NAMES)):
        if last_move is not None and mi == INV_MOVE_INDEX[last_move]:
            continue
        counts: dict[int, int] = {}
        for state in candidates:
            code = fast_obs_code(move_state(state, mi, perm_next, ori_next), data)
            counts[code] = counts.get(code, 0) + 1
        # Score challenge objective is average moves, not worst-case proof size:
        # minimize expected survivor count first, then the largest branch.
        worst = max(counts.values())
        expected_num = sum(count * count for count in counts.values())
        positive = len(candidates) - counts.get(0, 0)
        score = (expected_num, worst, -positive)
        if best_score is None or score < best_score:
            best_score = score
            best_mi = mi
            best_counts = counts
    return best_mi, best_counts


def split_candidates_by_observation(candidates: list[int], mi: int, observed: int, data: dict) -> list[int]:
    perm_next = data["perm_next"]
    ori_next = data["ori_next"]
    out: list[int] = []
    for state in candidates:
        nxt = move_state(state, mi, perm_next, ori_next)
        if fast_obs_code(nxt, data) == observed:
            out.append(nxt)
    return out


def candidate_solutions(
    candidates: list[int],
    data: dict,
    limit: int = 5000,
    *,
    policy: str = "coverage",
    lookahead_top: int = 24,
) -> list[tuple[int, list[int]]]:
    sample = candidates[:limit]
    seen: set[tuple[int, ...]] = set()
    out: list[tuple[int, list[int]]] = []
    for candidate in sample:
        solution = solve_known_state(candidate, data)
        if solution is None:
            continue
        key = tuple(solution)
        if key in seen:
            continue
        seen.add(key)
        coverage = 0
        for other in sample:
            end = apply_indices(other, solution, data["perm_next"], data["ori_next"])
            if fast_obs_code(end, data) == 63:
                coverage += 1
        out.append((coverage, solution))
    out.sort(key=lambda item: (-item[0], len(item[1])))
    if policy != "lookahead" or len(out) <= 1:
        return out
    return rerank_solutions_by_failed_trace_value(sample, out[:lookahead_top], data) + out[lookahead_top:]


def rerank_solutions_by_failed_trace_value(
    sample: list[int],
    attempts: list[tuple[int, list[int]]],
    data: dict,
) -> list[tuple[int, list[int]]]:
    n = len(sample)
    if n <= 1:
        return attempts
    scored: list[tuple[int, int, int, int, list[int]]] = []
    for coverage, solution in attempts:
        branches: dict[tuple[int, ...], int] = {}
        for state in sample:
            end, trace = observe_after_indices(state, solution, data)
            if fast_obs_code(end, data) == 63:
                continue
            key = tuple(trace)
            branches[key] = branches.get(key, 0) + 1
        failed = n - coverage
        split_cost = sum(count * count for count in branches.values())
        worst = max(branches.values(), default=0)
        # Preserve coverage as the main objective, but prefer attempts whose
        # failed masked trace shards the remaining candidates for the next try.
        scored.append((-coverage, split_cost, worst, len(solution), solution))
    scored.sort(key=lambda item: (item[0], item[1], item[2], item[3]))
    return [(-neg_coverage, solution) for neg_coverage, _split, _worst, _length, solution in scored]
    return out


def spread_sample(candidates: list[int], limit: int) -> list[int]:
    if limit <= 0 or len(candidates) <= limit:
        return candidates
    n = len(candidates)
    return [candidates[(i * n) // limit] for i in range(limit)]


def forward_solution_cost_for_true(
    true_state: int,
    candidates: list[int],
    data: dict,
    *,
    solution_sample: int,
    max_solution_tries: int,
) -> int:
    cur_true = true_state
    currents = candidates
    cost = 0
    tries = 0
    while currents and tries < max_solution_tries:
        attempts = candidate_solutions(currents, data, limit=solution_sample)
        if not attempts:
            return 10_000
        _coverage, attempt_solution = attempts[0]
        tries += 1
        end, attempt_trace = observe_after_indices(cur_true, attempt_solution, data)
        cost += len(attempt_solution)
        if fast_obs_code(end, data) == 63:
            return cost
        cur_true = end
        currents = advance_candidates_by_attempt_trace(currents, attempt_solution, attempt_trace, data)
    return cost + 10_000


def estimate_forward_solution_cost(
    candidates: list[int],
    data: dict,
    *,
    solution_sample: int,
    max_solution_tries: int,
    eval_sample: int,
) -> float:
    sample = spread_sample(candidates, eval_sample)
    if not sample:
        return 10_000.0
    total = 0
    for true_state in sample:
        total += forward_solution_cost_for_true(
            true_state,
            candidates,
            data,
            solution_sample=solution_sample,
            max_solution_tries=max_solution_tries,
        )
    return total / len(sample)


def estimate_top_solution_cost(candidates: list[int], data: dict, *, solution_sample: int) -> float:
    attempts = candidate_solutions(candidates, data, limit=solution_sample)
    if not attempts:
        return 10_000.0
    coverage, solution = attempts[0]
    denom = min(len(candidates), solution_sample)
    if coverage <= 0:
        return 10_000.0
    return len(solution) * (denom / coverage)


def best_cost_aware_probe(
    candidates: list[int],
    data: dict,
    *,
    last_move: int | None,
    solution_sample: int,
    max_solution_tries: int,
    eval_sample: int,
    min_gain: float,
) -> tuple[int | None, float, float, dict[int, int]]:
    del max_solution_tries, eval_sample
    base_cost = estimate_top_solution_cost(candidates, data, solution_sample=solution_sample)
    best_mi: int | None = None
    best_cost = base_cost
    best_counts: dict[int, int] = {}
    n = len(candidates)
    for mi in range(len(MOVE_NAMES)):
        if last_move is not None and mi == INV_MOVE_INDEX[last_move]:
            continue
        branches: dict[int, list[int]] = {}
        for state in candidates:
            nxt = move_state(state, mi, data["perm_next"], data["ori_next"])
            code = fast_obs_code(nxt, data)
            branches.setdefault(code, []).append(nxt)
        expected = 1.0
        for branch in branches.values():
            expected += (len(branch) / n) * estimate_top_solution_cost(branch, data, solution_sample=solution_sample)
        if expected + min_gain < best_cost:
            best_mi = mi
            best_cost = expected
            best_counts = {code: len(branch) for code, branch in branches.items()}
    return best_mi, base_cost, best_cost, best_counts


def filter_candidates_by_attempt_trace(candidates: list[int], attempt: list[int], trace: list[int], data: dict) -> list[int]:
    perm_next = data["perm_next"]
    ori_next = data["ori_next"]
    survivors: list[int] = []
    for candidate in candidates:
        cur = candidate
        ok = True
        for mi, code in zip(attempt, trace, strict=True):
            cur = move_state(cur, mi, perm_next, ori_next)
            if fast_obs_code(cur, data) != code:
                ok = False
                break
        if ok:
            survivors.append(candidate)
    return survivors


def advance_candidates_by_attempt_trace(candidates: list[int], attempt: list[int], trace: list[int], data: dict) -> list[int]:
    perm_next = data["perm_next"]
    ori_next = data["ori_next"]
    survivors: list[int] = []
    for candidate in candidates:
        cur = candidate
        ok = True
        for mi, code in zip(attempt, trace, strict=True):
            cur = move_state(cur, mi, perm_next, ori_next)
            if fast_obs_code(cur, data) != code:
                ok = False
                break
        if ok:
            survivors.append(cur)
    return sorted(set(survivors))


def refine_for_solution_coverage_local(
    cur: int,
    candidates: list[int],
    adaptive: list[int],
    data: dict,
    *,
    max_extra: int,
    coverage_threshold: float,
    solution_sample: int,
    last_move: int | None,
) -> tuple[int, list[int], list[int], int | None]:
    extra = 0
    while extra < max_extra and len(candidates) > 1:
        attempts = candidate_solutions(candidates, data, limit=solution_sample)
        if not attempts:
            break
        coverage, _solution = attempts[0]
        if coverage / min(len(candidates), solution_sample) >= coverage_threshold:
            break
        mi, _counts = best_observation_move(candidates, data, last_move)
        cur = move_state(cur, mi, data["perm_next"], data["ori_next"])
        code = fast_obs_code(cur, data)
        candidates = split_candidates_by_observation(candidates, mi, code, data)
        adaptive.append(mi)
        last_move = mi
        extra += 1
        if not candidates:
            break
    return cur, candidates, adaptive, last_move


def observe_after_indices(state: int, moves: list[int] | tuple[int, ...], data: dict) -> tuple[int, list[int]]:
    trace: list[int] = []
    cur = state
    for mi in moves:
        cur = move_state(cur, mi, data["perm_next"], data["ori_next"])
        trace.append(fast_obs_code(cur, data))
    return cur, trace


def active_solution_policy(args: argparse.Namespace, adaptive_count: int, probe_count: int = 0) -> str:
    if args.solution_policy == "adaptive-gated":
        return (
            "lookahead"
            if adaptive_count >= args.solution_adaptive_threshold and probe_count >= args.solution_lookahead_min_probe
            else "coverage"
        )
    return args.solution_policy


def adaptive_identify_local(
    initial_state: int,
    data: dict,
    *,
    probe_chunk: int,
    max_probe: int,
    max_adaptive: int,
    target_candidates: int,
    start_adaptive_candidates: int,
    probe_seed: int,
    prefilter_positives: int,
    adaptive_full: bool = False,
    adaptive_zero_batch: bool = False,
    adaptive_split_full: bool = False,
    adaptive_sample: int = DEFAULT_ADAPTIVE_SAMPLE,
    sample_rebuild: int = DEFAULT_SAMPLE_REBUILD,
    zero_batch_limit: int = 0,
    late_zero_batch_after: int = 0,
    late_zero_batch_limit: int = 0,
    late_split_after: int = 0,
    late_split_limit: int = 0,
) -> tuple[int, list[int], list[int], list[int], bool]:
    full_probe = random_probe(max_probe, probe_seed)
    probe: list[int] = []
    trace = [fast_obs_code(initial_state, data)]
    cur = initial_state
    candidates: list[int] = []
    positives = 1 if trace[0] else 0
    rng = random.Random(probe_seed ^ initial_state ^ 0xADAD2026)
    sample_currents: list[int] = []
    zero_batches = 0
    late_zero_batches = 0
    late_split_moves = 0
    if adaptive_full or adaptive_zero_batch or adaptive_split_full:
        sample_currents = sample_states_for_trace(
            trace,
            probe,
            data,
            want=adaptive_sample,
            max_draws=sample_rebuild,
            rng=rng,
        )

    while len(probe) < max_probe:
        use_late_zero_batch = (
            late_zero_batch_after > 0
            and len(probe) >= late_zero_batch_after
            and (late_zero_batch_limit <= 0 or late_zero_batches < late_zero_batch_limit)
        )
        use_late_split = (
            late_split_after > 0
            and len(probe) >= late_split_after
            and (late_split_limit <= 0 or late_split_moves < late_split_limit)
        )
        if (use_late_zero_batch or use_late_split) and not sample_currents:
            sample_currents = sample_states_for_trace(
                trace,
                probe,
                data,
                want=adaptive_sample,
                max_draws=sample_rebuild,
                rng=rng,
            )
        use_zero_batch = (
            (adaptive_zero_batch and sample_currents and (zero_batch_limit <= 0 or zero_batches < zero_batch_limit))
            or (use_late_zero_batch and sample_currents)
        )
        if use_zero_batch:
            chunk, sample_currents = build_zero_path_sample_chunk(
                sample_currents,
                data,
                length=min(probe_chunk, max_probe - len(probe)),
                last_move=probe[-1] if probe else None,
            )
            if not chunk:
                chunk = full_probe[len(probe) : min(max_probe, len(probe) + probe_chunk)]
            else:
                if use_late_zero_batch and not adaptive_zero_batch:
                    late_zero_batches += 1
                else:
                    zero_batches += 1
        elif adaptive_full and sample_currents:
            mi, _counts = best_sample_observation_move(sample_currents, data, probe[-1] if probe else None)
            chunk = [mi]
        elif adaptive_split_full and sample_currents:
            mi, _counts = best_sample_split_move(sample_currents, data, probe[-1] if probe else None)
            chunk = [mi]
        elif use_late_split and sample_currents:
            mi, _counts = best_sample_split_move(sample_currents, data, probe[-1] if probe else None)
            chunk = [mi]
            late_split_moves += 1
        else:
            chunk = full_probe[len(probe) : min(max_probe, len(probe) + probe_chunk)]
        cur, chunk_trace = observe_after_indices(cur, chunk, data)
        probe.extend(chunk)
        trace.extend(chunk_trace)
        positives += sum(1 for code in chunk_trace if code)
        if adaptive_full or adaptive_split_full or use_late_split or use_zero_batch:
            for mi, code in zip(chunk, chunk_trace, strict=True):
                sample_currents = split_sample_by_observation(sample_currents, mi, code, data)
            if ((adaptive_full or adaptive_split_full or use_late_split) and len(sample_currents) < max(200, adaptive_sample // 40)) or (
                use_zero_batch and len(sample_currents) < max(50, adaptive_sample // 100)
            ):
                sample_currents = sample_states_for_trace(
                    trace,
                    probe,
                    data,
                    want=adaptive_sample,
                    max_draws=sample_rebuild,
                    rng=rng,
                )
        if positives >= 2:
            candidates = valid_candidates(identify_current(trace, probe, data, prefilter_positives=prefilter_positives))
        if 0 < len(candidates) <= target_candidates:
            break
        if 0 < len(candidates) <= start_adaptive_candidates:
            break

    adaptive: list[int] = []
    last_move = probe[-1] if probe else None
    while candidates and len(candidates) > target_candidates and len(adaptive) < max_adaptive:
        mi, _counts = best_observation_move(candidates, data, last_move)
        cur = move_state(cur, mi, data["perm_next"], data["ori_next"])
        code = fast_obs_code(cur, data)
        candidates = split_candidates_by_observation(candidates, mi, code, data)
        adaptive.append(mi)
        last_move = mi

    return cur, candidates, probe, adaptive, cur in candidates


def solve_known_state(state: int, data: dict, max_front_depth: int = FRONT_DEPTH) -> list[int] | None:
    perm_next = data["perm_next"]
    ori_next = data["ori_next"]
    near = data["near"]
    if state in near:
        return list(near[state])

    q: deque[tuple[int, int, int, int]] = deque([(state, 0, 0, -1)])
    seen = {state}
    while q:
        cur, depth, path_code, last = q.popleft()
        if depth >= max_front_depth:
            continue
        for mi in range(len(MOVE_NAMES)):
            if last != -1 and mi == INV_MOVE_INDEX[last]:
                continue
            nxt = move_state(cur, mi, perm_next, ori_next)
            if nxt in seen:
                continue
            ndepth = depth + 1
            npath_code = path_code | (mi << (4 * depth))
            if nxt in near:
                prefix = [(npath_code >> (4 * i)) & 0xF for i in range(ndepth)]
                return prefix + list(near[nxt])
            seen.add(nxt)
            q.append((nxt, ndepth, npath_code, mi))
    return None


def moves_to_text(indices: list[int] | tuple[int, ...]) -> str:
    return " ".join(MOVE_NAMES[i] for i in indices)


def pow_solve(prefix: str, difficulty: int) -> str:
    whole, rem = divmod(difficulty, 8)
    i = 0
    while True:
        nonce = f"{i:x}"
        digest = hashlib.sha256((prefix + nonce).encode("ascii")).digest()
        if all(v == 0 for v in digest[:whole]) and (rem == 0 or digest[whole] >> (8 - rem) == 0):
            return nonce
        i += 1


class Client:
    def __init__(self, host: str, port: int):
        self.sock = socket.create_connection((host, port), timeout=15)
        self.sock.settimeout(10)
        self.buf = b""

    def recv_until(self, markers: tuple[bytes, ...], timeout: float = 20.0) -> bytes:
        end = time.time() + timeout
        while time.time() < end:
            if any(m in self.buf for m in markers):
                out = self.buf
                self.buf = b""
                return out
            try:
                chunk = self.sock.recv(4096)
            except socket.timeout:
                continue
            if not chunk:
                out = self.buf
                self.buf = b""
                return out
            self.buf += chunk
        out = self.buf
        self.buf = b""
        return out

    def sendline(self, line: str) -> None:
        self.sock.sendall(line.encode() + b"\n")


def parse_initial_code(text: bytes) -> int:
    matches = re.findall(rb"STATE code=(\d+)", text)
    if not matches:
        snippet = re.sub(rb"tt_[A-Za-z0-9_\-]+", b"[TOKEN]", text[-500:])
        raise RuntimeError(f"missing STATE code; last response={snippet!r}")
    return int(matches[-1])


def parse_trace_codes(text: bytes) -> list[int]:
    m = re.search(rb"TRACE count=(\d+) codes=([0-9,]*)", text)
    if not m:
        raise RuntimeError("missing TRACE line")
    count = int(m.group(1))
    codes = [] if not m.group(2) else [int(x) for x in m.group(2).split(b",")]
    if len(codes) != count:
        raise RuntimeError(f"trace count mismatch {count} != {len(codes)}")
    return codes


def output_advanced_cube(out: bytes, expected_next: int) -> bool:
    indices = [int(x) for x in re.findall(rb"CUBE index=(\d+)", out)]
    return any(i >= expected_next for i in indices)


def output_final(out: bytes) -> bool:
    return b"FINAL" in out or b"flag" in out.lower() or b"grey{" in out


def next_cube_code(out: bytes) -> int:
    state_codes = re.findall(rb"STATE code=(\d+)", out)
    if not state_codes:
        raise RuntimeError("missing next cube STATE code")
    return int(state_codes[-1])


def run_remote(args: argparse.Namespace) -> None:
    data = load_or_build_cache()
    ensure_fast_observations(data)
    full_probe = random_probe(args.max_probe, args.probe_seed)
    token_text = CHALLENGE_DIR.joinpath("README.md").read_text()
    token_match = re.search(r"tt_[A-Za-z0-9_\-]+", token_text)
    if not token_match:
        raise RuntimeError("team token not found in README")
    client = Client(args.host, args.port)
    banner = client.recv_until((b"TOKEN required",), timeout=10)
    if b"TOKEN required" not in banner:
        raise RuntimeError("did not reach token prompt")
    client.sendline(token_match.group(0))
    auth = client.recv_until((b"STATE code=", b"POW prefix"), timeout=10)
    m = re.search(rb"POW prefix=([^ ]+) difficulty=(\d+)", auth)
    if m:
        nonce = pow_solve(m.group(1).decode(), int(m.group(2)))
        print(f"[client] POW nonce={nonce}", flush=True)
        client.sendline(nonce)
        auth = client.recv_until((b"STATE code=",), timeout=30)
    current_code = parse_initial_code(auth)

    for cube_index in range(1, 101):
        print(f"[solve] cube={cube_index} initial_code={current_code}", flush=True)
        solved_this_cube = False
        out = b""
        attempts: list[tuple[int, list[int]]] = []
        if current_code == 63:
            solution: list[int] = []
        else:
            probe: list[int] = []
            trace = [current_code]
            currents: list[int] = []
            positives = 1 if current_code else 0
            rng = random.Random(args.probe_seed ^ cube_index ^ 0xADAD2026)
            sample_currents: list[int] = []
            zero_batches = 0
            late_zero_batches = 0
            late_split_moves = 0
            if args.adaptive_full or args.adaptive_zero_batch or args.adaptive_split_full:
                sample_currents = sample_states_for_trace(
                    trace,
                    probe,
                    data,
                    want=args.adaptive_sample,
                    max_draws=args.sample_rebuild,
                    rng=rng,
                )
            while len(probe) < args.max_probe:
                use_late_zero_batch = (
                    args.late_zero_batch_after > 0
                    and len(probe) >= args.late_zero_batch_after
                    and (args.late_zero_batch_limit <= 0 or late_zero_batches < args.late_zero_batch_limit)
                )
                use_late_split = (
                    args.late_split_after > 0
                    and len(probe) >= args.late_split_after
                    and (args.late_split_limit <= 0 or late_split_moves < args.late_split_limit)
                )
                if (use_late_zero_batch or use_late_split) and not sample_currents:
                    sample_currents = sample_states_for_trace(
                        trace,
                        probe,
                        data,
                        want=args.adaptive_sample,
                        max_draws=args.sample_rebuild,
                        rng=rng,
                    )
                use_zero_batch = (
                    (
                        args.adaptive_zero_batch
                        and sample_currents
                        and (args.zero_batch_limit <= 0 or zero_batches < args.zero_batch_limit)
                    )
                    or (use_late_zero_batch and sample_currents)
                )
                if use_zero_batch:
                    chunk, sample_currents = build_zero_path_sample_chunk(
                        sample_currents,
                        data,
                        length=min(args.probe_chunk, args.max_probe - len(probe)),
                        last_move=probe[-1] if probe else None,
                    )
                    if not chunk:
                        chunk = full_probe[len(probe) : min(args.max_probe, len(probe) + args.probe_chunk)]
                    else:
                        if use_late_zero_batch and not args.adaptive_zero_batch:
                            late_zero_batches += 1
                        else:
                            zero_batches += 1
                elif args.adaptive_full and sample_currents:
                    mi, _counts = best_sample_observation_move(sample_currents, data, probe[-1] if probe else None)
                    chunk = [mi]
                elif args.adaptive_split_full and sample_currents:
                    mi, _counts = best_sample_split_move(sample_currents, data, probe[-1] if probe else None)
                    chunk = [mi]
                elif use_late_split and sample_currents:
                    mi, _counts = best_sample_split_move(sample_currents, data, probe[-1] if probe else None)
                    chunk = [mi]
                    late_split_moves += 1
                else:
                    chunk = full_probe[len(probe) : min(args.max_probe, len(probe) + args.probe_chunk)]
                probe.extend(chunk)
                client.sendline("move " + moves_to_text(chunk))
                out = client.recv_until((b"READY", b"CUBE index="), timeout=30)
                chunk_codes = parse_trace_codes(out)
                trace.extend(chunk_codes)
                positives += sum(1 for c in chunk_codes if c)
                if args.adaptive_full or args.adaptive_split_full or use_late_split or use_zero_batch:
                    for mi, code in zip(chunk, chunk_codes, strict=True):
                        sample_currents = split_sample_by_observation(sample_currents, mi, code, data)
                    if ((args.adaptive_full or args.adaptive_split_full or use_late_split) and len(sample_currents) < max(200, args.adaptive_sample // 40)) or (
                        use_zero_batch and len(sample_currents) < max(50, args.adaptive_sample // 100)
                    ):
                        sample_currents = sample_states_for_trace(
                            trace,
                            probe,
                            data,
                            want=args.adaptive_sample,
                            max_draws=args.sample_rebuild,
                            rng=rng,
                        )
                if output_final(out):
                    print("[solve] final output reached", flush=True)
                    return
                if output_advanced_cube(out, cube_index + 1):
                    solved_this_cube = True
                    break
                if positives >= 2:
                    currents = valid_candidates(identify_current(trace, probe, data, prefilter_positives=args.prefilter_positives))
                print(
                    f"[solve] probe_moves={len(probe)} candidates={len(currents)} "
                    f"positives={positives}",
                    flush=True,
                )
                if 0 < len(currents) <= args.target_candidates:
                    break
                if 0 < len(currents) <= args.start_adaptive_candidates:
                    break
            if solved_this_cube:
                current_code = next_cube_code(out)
                continue
            if not currents:
                raise RuntimeError("probe did not identify candidates; increase --max-probe/try a different seed")

            last_move = probe[-1] if probe else None
            adaptive_moves = 0
            while len(currents) > args.target_candidates and adaptive_moves < args.max_adaptive:
                mi, counts = best_observation_move(currents, data, last_move)
                client.sendline("move " + MOVE_NAMES[mi])
                out = client.recv_until((b"READY", b"CUBE index=", b"FINAL", b"flag", b"grey{"), timeout=30)
                if output_final(out):
                    print("[solve] final output reached", flush=True)
                    return
                if output_advanced_cube(out, cube_index + 1):
                    solved_this_cube = True
                    break
                code = parse_trace_codes(out)[-1]
                currents = split_candidates_by_observation(currents, mi, code, data)
                adaptive_moves += 1
                last_move = mi
                print(
                    f"[solve] adaptive_moves={adaptive_moves} move={MOVE_NAMES[mi]} "
                    f"code={code} candidates={len(currents)} branches={len(counts)}",
                    flush=True,
                )
                if not currents:
                    raise RuntimeError("adaptive filter eliminated all candidates")
            if solved_this_cube:
                current_code = next_cube_code(out)
                continue

            if args.solve_aware_adaptive:
                last_move = probe[-1] if not adaptive_moves and probe else last_move
                extra = 0
                while extra < args.post_adaptive and len(currents) > 1:
                    coverage_attempts = candidate_solutions(currents, data, limit=args.solution_sample)
                    if not coverage_attempts:
                        break
                    coverage, _coverage_solution = coverage_attempts[0]
                    denom = min(len(currents), args.solution_sample)
                    if coverage / denom >= args.coverage_threshold:
                        break
                    mi, counts = best_observation_move(currents, data, last_move)
                    client.sendline("move " + MOVE_NAMES[mi])
                    out = client.recv_until((b"READY", b"CUBE index=", b"FINAL", b"flag", b"grey{"), timeout=30)
                    if output_final(out):
                        print("[solve] final output reached", flush=True)
                        return
                    if output_advanced_cube(out, cube_index + 1):
                        solved_this_cube = True
                        break
                    code = parse_trace_codes(out)[-1]
                    currents = split_candidates_by_observation(currents, mi, code, data)
                    adaptive_moves += 1
                    extra += 1
                    last_move = mi
                    print(
                        f"[solve] solve_aware_adaptive extra={extra} move={MOVE_NAMES[mi]} "
                        f"code={code} candidates={len(currents)} branches={len(counts)}",
                        flush=True,
                    )
                    if not currents:
                        raise RuntimeError("solve-aware adaptive filter eliminated all candidates")
                if solved_this_cube:
                    current_code = next_cube_code(out)
                    continue

            if args.cost_aware_adaptive:
                last_move = probe[-1] if not adaptive_moves and probe else last_move
                extra = 0
                while extra < args.cost_aware_extra and len(currents) > 1:
                    mi, base_cost, probe_cost, counts = best_cost_aware_probe(
                        currents,
                        data,
                        last_move=last_move,
                        solution_sample=args.solution_sample,
                        max_solution_tries=args.max_solution_tries,
                        eval_sample=args.cost_eval_sample,
                        min_gain=args.cost_min_gain,
                    )
                    if mi is None:
                        break
                    client.sendline("move " + MOVE_NAMES[mi])
                    out = client.recv_until((b"READY", b"CUBE index=", b"FINAL", b"flag", b"grey{"), timeout=30)
                    if output_final(out):
                        print("[solve] final output reached", flush=True)
                        return
                    if output_advanced_cube(out, cube_index + 1):
                        solved_this_cube = True
                        break
                    code = parse_trace_codes(out)[-1]
                    currents = split_candidates_by_observation(currents, mi, code, data)
                    adaptive_moves += 1
                    extra += 1
                    last_move = mi
                    print(
                        f"[solve] cost_aware_adaptive extra={extra} move={MOVE_NAMES[mi]} "
                        f"code={code} candidates={len(currents)} branches={len(counts)} "
                        f"base_cost={base_cost:.2f} probe_cost={probe_cost:.2f}",
                        flush=True,
                    )
                    if not currents:
                        raise RuntimeError("cost-aware adaptive filter eliminated all candidates")
                if solved_this_cube:
                    current_code = next_cube_code(out)
                    continue

            solution = []
            if len(currents) > args.max_candidates_to_solve:
                raise RuntimeError(
                    f"candidate set still too large after probing: {len(currents)} > {args.max_candidates_to_solve}"
                )
            policy = active_solution_policy(args, adaptive_moves, len(probe))
            attempts = candidate_solutions(
                currents,
                data,
                limit=args.solution_sample,
                policy=policy,
                lookahead_top=args.solution_lookahead_top,
            )
            if not attempts:
                raise RuntimeError(f"no solution found for {len(currents)} candidate states")
            solution = attempts[0][1]

        if not solution:
            client.sendline("state")
            out = client.recv_until((b"READY",), timeout=10)
        else:
            solved_this_cube = False
            attempt_index = 0
            while currents and attempt_index < args.max_solution_tries:
                policy = active_solution_policy(args, adaptive_moves, len(probe))
                refreshed = candidate_solutions(
                    currents,
                    data,
                    limit=args.solution_sample,
                    policy=policy,
                    lookahead_top=args.solution_lookahead_top,
                )
                if not refreshed:
                    break
                _coverage, attempt_solution = refreshed[0]
                attempt_index += 1
                print(
                    f"[solve] solution_try={attempt_index} len={len(attempt_solution)} candidates={len(currents)}",
                    flush=True,
                )
                client.sendline("move " + moves_to_text(attempt_solution))
                out = client.recv_until((b"READY", b"FINAL", b"flag", b"grey{"), timeout=30)
                if output_final(out) or output_advanced_cube(out, cube_index + 1):
                    solved_this_cube = True
                    break
                try:
                    attempt_trace = parse_trace_codes(out)
                    if args.forward_solution_tries:
                        currents = advance_candidates_by_attempt_trace(currents, attempt_solution, attempt_trace, data)
                    else:
                        currents = filter_candidates_by_attempt_trace(currents, attempt_solution, attempt_trace, data)
                    print(f"[solve] failed_solution_filtered candidates={len(currents)}", flush=True)
                except RuntimeError:
                    pass
                if not args.forward_solution_tries:
                    # Wrong candidate: return to the post-probe state before trying the next solution.
                    rollback = inverse_indices(attempt_solution)
                    print(f"[solve] rollback_len={len(rollback)}", flush=True)
                    client.sendline("move " + moves_to_text(rollback))
                    rollback_out = client.recv_until((b"READY",), timeout=30)
                    out += rollback_out
            if not solved_this_cube:
                raise RuntimeError("all candidate solutions failed")

        if output_final(out):
            print("[solve] final output reached", flush=True)
            return
        current_code = next_cube_code(out)
        gc.collect()


def selftest(args: argparse.Namespace) -> None:
    data = load_or_build_cache()
    ensure_fast_observations(data)
    solved = 0
    total_moves = 0
    worst_moves = 0
    total_commands = 0
    worst_commands = 0
    total_probe_commands = 0
    total_solution_commands = 0
    total_failed_solution_tries = 0
    start_time = time.perf_counter()
    for seed in range(args.start_seed, args.start_seed + args.trials):
        trial_start = time.perf_counter()
        state_obj, _shuffle = shuffled_state(length=22, seed=seed)
        state = pack(rank_perm(state_obj.permutation), rank_ori(state_obj.orientation))
        true_current, currents, probe, adaptive, ok_ident = adaptive_identify_local(
            state,
            data,
            probe_chunk=args.probe_chunk,
            max_probe=args.max_probe,
            max_adaptive=args.max_adaptive,
            target_candidates=args.target_candidates,
            start_adaptive_candidates=args.start_adaptive_candidates,
            probe_seed=args.probe_seed,
            prefilter_positives=args.prefilter_positives,
            adaptive_full=args.adaptive_full,
            adaptive_zero_batch=args.adaptive_zero_batch,
            adaptive_split_full=args.adaptive_split_full,
            adaptive_sample=args.adaptive_sample,
            sample_rebuild=args.sample_rebuild,
            zero_batch_limit=args.zero_batch_limit,
            late_zero_batch_after=args.late_zero_batch_after,
            late_zero_batch_limit=args.late_zero_batch_limit,
            late_split_after=args.late_split_after,
            late_split_limit=args.late_split_limit,
        )

        solve_moves = 0
        tries = 0
        failed_solution_tries = 0
        ok_solve = False
        if ok_ident and 0 < len(currents) <= args.max_candidates_to_solve:
            if args.solve_aware_adaptive:
                true_current, currents, adaptive, _last_move = refine_for_solution_coverage_local(
                    true_current,
                    currents,
                    adaptive,
                    data,
                    max_extra=args.post_adaptive,
                    coverage_threshold=args.coverage_threshold,
                    solution_sample=args.solution_sample,
                    last_move=(adaptive[-1] if adaptive else (probe[-1] if probe else None)),
                )
            if args.cost_aware_adaptive:
                last_move = adaptive[-1] if adaptive else (probe[-1] if probe else None)
                extra = 0
                while extra < args.cost_aware_extra and len(currents) > 1:
                    mi, _base_cost, _probe_cost, _counts = best_cost_aware_probe(
                        currents,
                        data,
                        last_move=last_move,
                        solution_sample=args.solution_sample,
                        max_solution_tries=args.max_solution_tries,
                        eval_sample=args.cost_eval_sample,
                        min_gain=args.cost_min_gain,
                    )
                    if mi is None:
                        break
                    true_current = move_state(true_current, mi, data["perm_next"], data["ori_next"])
                    code = fast_obs_code(true_current, data)
                    currents = split_candidates_by_observation(currents, mi, code, data)
                    adaptive.append(mi)
                    last_move = mi
                    extra += 1
                    if not currents:
                        break
            while currents and tries < args.max_solution_tries:
                policy = active_solution_policy(args, len(adaptive), len(probe))
                attempts = candidate_solutions(
                    currents,
                    data,
                    limit=args.solution_sample,
                    policy=policy,
                    lookahead_top=args.solution_lookahead_top,
                )
                if not attempts:
                    break
                _coverage, attempt_solution = attempts[0]
                tries += 1
                end, attempt_trace = observe_after_indices(true_current, attempt_solution, data)
                solve_moves += len(attempt_solution)
                if obs_code(end) == 63:
                    ok_solve = True
                    break
                failed_solution_tries += 1
                if args.forward_solution_tries:
                    true_current = end
                    currents = advance_candidates_by_attempt_trace(currents, attempt_solution, attempt_trace, data)
                else:
                    currents = filter_candidates_by_attempt_trace(currents, attempt_solution, attempt_trace, data)
                    solve_moves += len(attempt_solution)
                if not currents:
                    break
        moves = len(probe) + len(adaptive) + solve_moves
        if args.adaptive_full or args.adaptive_split_full:
            probe_commands = len(probe)
        elif args.late_split_after > 0:
            fixed_part = min(len(probe), args.late_split_after)
            split_part = max(0, len(probe) - args.late_split_after)
            probe_commands = ((fixed_part + args.probe_chunk - 1) // args.probe_chunk if fixed_part else 0) + split_part
        else:
            probe_commands = (len(probe) + args.probe_chunk - 1) // args.probe_chunk if probe else 0
        adaptive_commands = len(adaptive)
        solution_commands = tries if args.forward_solution_tries else tries + failed_solution_tries
        commands = probe_commands + adaptive_commands + solution_commands
        total_moves += moves
        total_commands += commands
        total_probe_commands += probe_commands
        total_solution_commands += solution_commands
        total_failed_solution_tries += failed_solution_tries
        worst_moves = max(worst_moves, moves)
        worst_commands = max(worst_commands, commands)
        trial_seconds = time.perf_counter() - trial_start
        print(
            f"trial={seed} moves={moves} probe={len(probe)} adaptive={len(adaptive)} "
            f"commands={commands} probe_commands={probe_commands} solution_commands={solution_commands} "
            f"failed_solution_tries={failed_solution_tries} candidates={len(currents)} "
            f"ident={ok_ident} tries={tries} seconds={trial_seconds:.4f} solved={ok_solve}",
            flush=True,
        )
        if ok_ident and ok_solve:
            solved += 1
        gc.collect()
    avg = total_moves / args.trials if args.trials else 0.0
    avg_commands = total_commands / args.trials if args.trials else 0.0
    avg_probe_commands = total_probe_commands / args.trials if args.trials else 0.0
    avg_solution_commands = total_solution_commands / args.trials if args.trials else 0.0
    seconds_per_cube = (time.perf_counter() - start_time) / args.trials if args.trials else 0.0
    projected_cpu_100 = seconds_per_cube * 100
    projected_with_rtt_100 = projected_cpu_100 + (avg_commands * 100 * args.assumed_rtt_ms / 1000)
    print(
        f"SELFTEST solved={solved}/{args.trials} average_moves={avg:.2f} worst_moves={worst_moves} "
        f"average_commands={avg_commands:.2f} worst_commands={worst_commands} "
        f"average_probe_commands={avg_probe_commands:.2f} average_solution_commands={avg_solution_commands:.2f} "
        f"failed_solution_tries={total_failed_solution_tries} seconds_per_cube={seconds_per_cube:.4f} "
        f"projected_cpu_100={projected_cpu_100:.2f}s assumed_rtt_ms={args.assumed_rtt_ms:.1f} "
        f"projected_with_rtt_100={projected_with_rtt_100:.2f}s"
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--probe-seed", type=int, default=DEFAULT_PROBE_SEED)
    parser.add_argument("--probe-chunk", type=int, default=DEFAULT_PROBE_CHUNK)
    parser.add_argument("--max-probe", type=int, default=DEFAULT_MAX_PROBE)
    parser.add_argument("--max-adaptive", type=int, default=DEFAULT_MAX_ADAPTIVE)
    parser.add_argument("--target-candidates", type=int, default=DEFAULT_TARGET_CANDIDATES)
    parser.add_argument("--start-adaptive-candidates", type=int, default=DEFAULT_START_ADAPTIVE_CANDIDATES)
    parser.add_argument("--max-candidates-to-solve", type=int, default=DEFAULT_MAX_CANDIDATES_TO_SOLVE)
    parser.add_argument("--prefilter-positives", type=int, default=DEFAULT_PREFILTER_POSITIVES)
    parser.add_argument("--adaptive-full", action="store_true")
    parser.add_argument("--adaptive-zero-batch", action="store_true")
    parser.add_argument("--adaptive-split-full", action="store_true")
    parser.add_argument("--adaptive-sample", type=int, default=DEFAULT_ADAPTIVE_SAMPLE)
    parser.add_argument("--sample-rebuild", type=int, default=DEFAULT_SAMPLE_REBUILD)
    parser.add_argument("--zero-batch-limit", type=int, default=0)
    parser.add_argument("--late-zero-batch-after", type=int, default=0)
    parser.add_argument("--late-zero-batch-limit", type=int, default=0)
    parser.add_argument("--late-split-after", type=int, default=0)
    parser.add_argument("--late-split-limit", type=int, default=0)
    parser.add_argument("--solution-sample", type=int, default=500)
    parser.add_argument("--solution-policy", choices=("coverage", "lookahead", "adaptive-gated"), default="coverage")
    parser.add_argument("--solution-lookahead-top", type=int, default=24)
    parser.add_argument("--solution-adaptive-threshold", type=int, default=6)
    parser.add_argument("--solution-lookahead-min-probe", type=int, default=0)
    parser.add_argument("--max-solution-tries", type=int, default=32)
    parser.add_argument("--solve-aware-adaptive", action="store_true")
    parser.add_argument("--post-adaptive", type=int, default=8)
    parser.add_argument("--coverage-threshold", type=float, default=0.75)
    parser.add_argument("--cost-aware-adaptive", action="store_true")
    parser.add_argument("--cost-aware-extra", type=int, default=8)
    parser.add_argument("--cost-eval-sample", type=int, default=80)
    parser.add_argument("--cost-min-gain", type=float, default=1.0)
    parser.add_argument("--forward-solution-tries", action="store_true")
    sub = parser.add_subparsers(dest="cmd", required=True)
    st = sub.add_parser("selftest")
    st.add_argument("--trials", type=int, default=20)
    st.add_argument("--start-seed", type=int, default=0)
    st.add_argument("--assumed-rtt-ms", type=float, default=100.0)
    rr = sub.add_parser("remote")
    rr.add_argument("--host", default="challs.nusgreyhats.org")
    rr.add_argument("--port", type=int, default=35167)
    args = parser.parse_args()
    if args.cmd == "selftest":
        selftest(args)
    elif args.cmd == "remote":
        run_remote(args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
