"""
Real-time all-gates client for challenge "67" (six-seven).

World model (empirically confirmed by probes 1 & 2):
  - video-frame gate is WALL-CLOCK based: must stream >=80 frames at >=4 fps,
    each >=320px wide, entropy-valid (noise passes). Instant blast -> 1008
    "Not enough camera frames".
  - snapshot-challenge gate: server sends snapshot_challenge every ~Ns; each must
    be answered within deadlineMs(1200) with a REAL two-hand image whose detected
    per-side median-anchor Y matches the claimed leftY/rightY within 0.1. Need
    >=10 accepted; missing ratio >0.2 -> 1008 "Keep both hands visible".
  - flap trace is replayed in SIM-TIME from traceAtMs, DECOUPLED from wall-clock.
    So a ~98s-sim winning trace fits inside a ~60s wall-clock anti-cheat session;
    all flaps may be sent up front.
  - verified{valid,won,flag,score,...} returned after finish. verified.score is
    the server's replayed score -> calibration ORACLE.

Usage (operator-gated; import is side-effect free):
  player.py --connect --flaps "0,380,760,..."      # explicit trace
  player.py --connect --trace-file trace_win.json  # {"flaps_ms":[...]}
  player.py --connect --calib                      # built-in cadence trace for dt calibration
"""
import argparse
import asyncio
import base64
import bisect
import io
import json
import os
import time

import numpy as np
from PIL import Image

try:
    import websockets
except Exception as e:  # pragma: no cover
    websockets = None
    _IMP_ERR = e

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "assets")
# IMPORTANT: use the FULL-resolution 800x560 snapshot. The server re-runs hand
# detection on the submitted image; the downscaled 400x280 version is too small
# for its detector (live run rejected it even on a 93ms round-trip = a CONTENT
# failure, not a deadline miss), while the 800x560 image is accepted (probe #3).
# The 1200ms deadline is a SEPARATE problem solved by keeping OTHER traffic light
# (tiny low-rate video frames) so this 47KB snapshot rides a clear pipe.
SNAPSHOT_JPG = os.path.join(ASSETS, "snapshot.jpg")
LANDMARKS_JSON = os.path.join(ASSETS, "snapshot_landmarks.json")


# ---------------------------------------------------------------------------
# Assets
# ---------------------------------------------------------------------------
def median(xs):
    s = sorted(xs)
    m = len(s) // 2
    return (s[m - 1] + s[m]) / 2 if len(s) % 2 == 0 else s[m]


def load_snapshot_asset():
    """Return (data_url, leftY, rightY) computed from the saved landmarks the
    same way the server will: per-hand median anchor, side by x>=0.5."""
    with open(SNAPSHOT_JPG, "rb") as f:
        raw = f.read()
    data_url = "data:image/jpeg;base64," + base64.b64encode(raw).decode("ascii")
    hands = json.load(open(LANDMARKS_JSON))
    leftY = rightY = None
    for hand in hands:
        ax = median([p["x"] for p in hand])
        ay = median([p["y"] for p in hand])
        if ax >= 0.5:
            leftY = ay   # side 0
        else:
            rightY = ay  # side 1
    return data_url, leftY, rightY, len(raw)


_NOISE_CACHE = []


def noise_frames(n=24, width=320, height=180, quality=22):
    """Pre-render a small pool of distinct noise JPEG data URLs (entropy-valid,
    width>=320). Cycled to vary bytes without per-frame CPU. Kept SMALL
    (320x180 q22 ~= 16KB b64, vs the old 320x240 q42 ~= 38KB) so the steady-state
    video upload stays well under the uplink and never backs up the send buffer
    -- that backlog was what made snapshot answers miss the 1200ms deadline."""
    global _NOISE_CACHE
    if _NOISE_CACHE:
        return _NOISE_CACHE
    rng = np.random.default_rng(1234)
    for i in range(n):
        arr = rng.integers(0, 256, size=(height, width, 3), dtype=np.uint8)
        buf = io.BytesIO()
        Image.fromarray(arr, "RGB").save(buf, format="JPEG", quality=quality)
        _NOISE_CACHE.append("data:image/jpeg;base64," +
                            base64.b64encode(buf.getvalue()).decode("ascii"))
    return _NOISE_CACHE


_FRESH_RNG = np.random.default_rng(20260531)
_BASE_IMG = None


def _base_img():
    """The real two-hand snapshot as an RGB array (800x560), loaded once."""
    global _BASE_IMG
    if _BASE_IMG is None:
        _BASE_IMG = np.asarray(Image.open(SNAPSHOT_JPG).convert("RGB"))
    return _BASE_IMG


def hand_frame(width=800, quality=50, noise_sigma=12.0, max_shift=12, bright=10):
    """A UNIQUE video frame that STILL CONTAINS TWO DETECTABLE HANDS. The server
    runs hand detection on the video-frame stream too: a feed of hand-less noise
    closes 1008 'Both hands weren't visible in enough frames'. So start from the
    real two-hand image and add per-frame jitter -- small translation (apparent
    motion -> reads as a live camera, defeats 'frozen'), brightness, and gaussian
    noise (byte-unique -> defeats 'duplicated') -- kept small enough that BOTH
    hands stay detectable (verified locally: 24/24, anchor delta < 0.03 vs the
    claimed leftY/rightY). Full 800px width because the server's detector rejects
    the downscaled 400px image (the 800px snapshot is the only confirmed-detectable
    size)."""
    base = _base_img()
    h0, w0 = base.shape[:2]
    if width != w0:
        im = Image.fromarray(base).resize((width, round(h0 * width / w0)), Image.LANCZOS)
        arr = np.asarray(im).astype(np.int16)
    else:
        arr = base.astype(np.int16)
    dx = int(_FRESH_RNG.integers(-max_shift, max_shift + 1))
    dy = int(_FRESH_RNG.integers(-max_shift, max_shift + 1))
    arr = np.roll(arr, (dy, dx), axis=(0, 1))
    arr = arr + int(_FRESH_RNG.integers(-bright, bright + 1))
    arr = arr + _FRESH_RNG.normal(0, noise_sigma, arr.shape)
    arr = np.clip(arr, 0, 255).astype(np.uint8)
    buf = io.BytesIO()
    Image.fromarray(arr, "RGB").save(buf, format="JPEG", quality=quality)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode("ascii")


# --- gesture motion: make the two hands OSCILLATE OUT OF PHASE -------------
# The server runs gesture detection (gesture.js) on the video-frame stream and
# rejects a run where the hands "didn't move enough for a real 67 run". A flap is
# registered when delta = rightAnchor.y - leftAnchor.y crosses +-0.08 repeatedly,
# i.e. the two hands ALTERNATE which is higher. side0/leftY sits at x~0.81 (RIGHT
# image half), side1/rightY at x~0.25 (LEFT half) -> vertical-shift each half
# oppositely. Verified (build_gesture.py): 2 hands detected throughout, detected
# anchors track the target within 0.005, delta swings +-0.24.
__BASE_ANCHORS = None


def base_anchors():
    """(b0=side0/leftY, b1=side1/rightY) median baselines from saved landmarks."""
    global __BASE_ANCHORS
    if __BASE_ANCHORS is None:
        b0 = b1 = None
        for h in json.load(open(LANDMARKS_JSON)):
            ax = median([p["x"] for p in h]); ay = median([p["y"] for p in h])
            if ax >= 0.5:
                b0 = ay
            else:
                b1 = ay
        __BASE_ANCHORS = (b0, b1)
    return __BASE_ANCHORS


GEST_AMP = 0.12   # delta swings ~+-0.24, well past the 0.08 gesture band
GEST_FREQ = 1.0   # Hz: ~1 gesture-flap per second of run


def anchors_at(el_s):
    """(leftY, rightY) at elapsed seconds -- the two hands 180deg out of phase.
    Legacy generic oscillation; only used if no --hands-file trajectory is loaded."""
    import math
    b0, b1 = base_anchors()
    s = math.sin(2 * math.pi * GEST_FREQ * el_s)
    return (b0 - GEST_AMP * s, b1 + GEST_AMP * s)


# --- designed hands trajectory (from generate.py) ----------------------------
# The server DERIVES flaps from the `hands` stream via gesture.js (explicit flap
# events are ignored in camera mode). So the winning flap schedule is ENCODED in
# the hand motion: a pre-built stream of (traceAtMs,leftY,rightY) samples whose
# gesture-derived flaps == a winning trace_dtD. Video frames + snapshot replies
# sample this SAME trajectory (step-hold) so all streams stay consistent.
_TRAJ = []          # sorted list of (traceAtMs:int, leftY, rightY)
_TRAJ_TS = []       # the traceAtMs column, for bisect


def load_trajectory(samples):
    global _TRAJ, _TRAJ_TS
    _TRAJ = sorted((int(t), float(ly), float(ry)) for (t, ly, ry) in samples)
    _TRAJ_TS = [s[0] for s in _TRAJ]


def traj_at(el_s):
    """(leftY,rightY) at elapsed seconds: the most recent designed sample (step-hold).
    Falls back to the legacy sine if no trajectory was loaded."""
    if not _TRAJ:
        return anchors_at(el_s)
    t_ms = el_s * 1000.0
    i = bisect.bisect_right(_TRAJ_TS, t_ms) - 1
    if i < 0:
        i = 0
    return _TRAJ[i][1], _TRAJ[i][2]


def _vshift(block, dpx, H):
    out = np.empty_like(block)
    if dpx == 0:
        return block.copy()
    if dpx > 0:
        out[dpx:] = block[:H - dpx]; out[:dpx] = block[0]
    else:
        out[:H + dpx] = block[-dpx:]; out[H + dpx:] = block[-1]
    return out


def gesture_frame(left_y, right_y, noise_sigma=10.0, bright=8, quality=50):
    """800px frame with side0 hand (right half) at left_y, side1 hand (left half)
    at right_y, + per-frame noise for byte-uniqueness. Detected anchors == claimed
    (left_y,right_y) within 0.005, so it doubles as a consistent snapshot reply."""
    base = _base_img()
    H, W = base.shape[:2]; split = W // 2
    b0, b1 = base_anchors()
    img = base.astype(np.int16).copy()
    img[:, split:] = _vshift(base[:, split:].astype(np.int16), int(round((left_y - b0) * H)), H)
    img[:, :split] = _vshift(base[:, :split].astype(np.int16), int(round((right_y - b1) * H)), H)
    img = img + int(_FRESH_RNG.integers(-bright, bright + 1))
    img = img + _FRESH_RNG.normal(0, noise_sigma, img.shape)
    img = np.clip(img, 0, 255).astype(np.uint8)
    buf = io.BytesIO()
    Image.fromarray(img, "RGB").save(buf, format="JPEG", quality=quality)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode("ascii")


def fresh_noise(width=320, height=180, quality=30):
    """A UNIQUE camera-like frame every call. The server's video gate rejects a
    'frozen or duplicated' feed (closed 1008 when we cycled a 24-frame pool ->
    byte-identical frames every 24). So: full random noise (high entropy -> passes
    the 'valid' gate) blended 50/50 with a per-frame RANDOM SOLID TINT (gives each
    frame a distinct dominant colour, so even a downsampled/perceptual duplicate
    check sees motion). No two frames repeat."""
    noise = _FRESH_RNG.integers(0, 256, size=(height, width, 3), dtype=np.uint8)
    tint = _FRESH_RNG.integers(0, 256, size=(1, 1, 3), dtype=np.uint8)
    # 75% noise (keeps entropy well above the 'valid' floor) + 25% per-frame tint
    arr = ((3 * noise.astype(np.uint16) + tint.astype(np.uint16)) // 4).astype(np.uint8)
    buf = io.BytesIO()
    Image.fromarray(arr, "RGB").save(buf, format="JPEG", quality=quality)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode("ascii")


def now_ms():
    return int(time.time() * 1000)


# ---------------------------------------------------------------------------
# Built-in calibration trace: fixed-cadence flaps -> dies at a dt-dependent
# score, giving a calibration datapoint for verified.score.
# ---------------------------------------------------------------------------
def calib_trace(period_ms=360, count=40):
    return [i * period_ms for i in range(count)]


# ---------------------------------------------------------------------------
# Main client
# ---------------------------------------------------------------------------
async def play(url, hands_stream, stream_end_s=100.0, finish_score=67,
               target_snapshots=11, max_run_s=120.0, video_fps=4.5,
               video_pause_ms=500, min_run_s=0.0, hands_fps=10.0,
               snap_drain_ms=120.0, verbose=True, log_path=None):
    if websockets is None:
        raise RuntimeError(f"websockets import failed: {_IMP_ERR}")

    data_url, leftY, rightY, jpg_len = load_snapshot_asset()
    pool = noise_frames()
    log_lines = []

    def log(*a):
        line = " ".join(str(x) for x in a)
        if verbose:
            print(line, flush=True)
        log_lines.append(line)

    log(f"ASSET snapshot.jpg={jpg_len}B leftY={leftY:.5f} rightY={rightY:.5f} "
        f"hands_samples={len(hands_stream)} stream_end={stream_end_s:.1f}s "
        f"(NO explicit flaps; flaps are DERIVED from the hands stream)")

    state = dict(challenges=0, accepted=0, rejected=0, verified=None,
                 closed=None, snap_results=[], chal_times=[], first_chal=None,
                 finished=False, hands_sent=0, hands_done=False)
    sent_at = {}  # challengeId -> monotonic send time (for turnaround logging)
    send_lock = asyncio.Lock()
    stop = asyncio.Event()
    pause_video_until = 0.0
    t0 = None

    async with websockets.connect(url, max_size=None, ping_interval=None,
                                  open_timeout=15, close_timeout=5) as ws:

        async def send_json(obj):
            async with send_lock:
                await ws.send(json.dumps(obj))

        # 1) welcome
        raw = await asyncio.wait_for(ws.recv(), timeout=10)
        welcome = json.loads(raw)
        state["welcome"] = welcome
        t0 = time.monotonic()

        def el_ms():
            return int((time.monotonic() - t0) * 1000)

        # 2) restart ONLY. NO explicit flaps: the server ignores {type:flap} in a
        # camera run ("explicit flap events are not trusted") and DERIVES flaps from
        # the `hands` stream. The winning schedule is encoded in the hand motion.
        await send_json({"type": "restart", "traceAtMs": 0, "clientTime": now_ms()})
        log(f"SENT restart (no flaps) at wall-clock {el_ms()}ms; "
            f"streaming {len(hands_stream)} designed hands samples")

        async def video_loop():
            nonlocal pause_video_until
            seq = 0
            interval = 1.0 / video_fps
            while not stop.is_set():
                now = time.monotonic()
                if now < pause_video_until:
                    await asyncio.sleep(0.02)
                    continue
                seq += 1
                ly, ry = traj_at(el_ms() / 1000.0)
                await send_json({
                    "type": "video_frame", "sequence": seq,
                    "leftY": ly, "rightY": ry, "handCount": 2,
                    # UNIQUE per frame (anti frozen/dup), 2 detectable hands (anti
                    # 'both hands weren't visible'), and OSCILLATING (anti 'hands
                    # didn't move enough') -- samples the SAME designed trajectory
                    # the hands stream uses, so video<->hands stay consistent.
                    "image": gesture_frame(ly, ry),
                    "clientTime": now_ms(), "traceAtMs": el_ms(),
                })
                await asyncio.sleep(interval)

        async def hands_loop():
            # Real-time scheduler over the DESIGNED hands stream. Each sample carries
            # its designed traceAtMs (the gesture clock the server derives flaps from);
            # we emit it once wall-clock reaches that time. The server uses traceAtMs
            # (not arrival), so a snapshot pause only DELAYS sends -- derivation stays
            # exact. This is the entire solve: the gesture-derived flaps == the winning
            # trace. NO explicit flaps are ever sent.
            idx = 0
            n = len(hands_stream)
            while not stop.is_set() and idx < n:
                if time.monotonic() < pause_video_until:
                    await asyncio.sleep(0.01)
                    continue
                now_el = el_ms()
                burst = 0
                while idx < n and hands_stream[idx][0] <= now_el and burst < 24:
                    t_at, ly, ry = hands_stream[idx]
                    await send_json({
                        "type": "hands", "leftY": ly, "rightY": ry, "handCount": 2,
                        "clientTime": now_ms(), "traceAtMs": int(t_at),
                    })
                    idx += 1
                    burst += 1
                state["hands_sent"] = idx
                await asyncio.sleep(0.008)
            state["hands_done"] = True
            log(f"HANDS-STREAM done: {idx}/{n} samples sent @{el_ms()}ms")
            # keep a quiet hold so the socket isn't silent until finish (held A; no
            # crossings -> no spurious derived flaps)
            while not stop.is_set():
                if time.monotonic() < pause_video_until:
                    await asyncio.sleep(0.02)
                    continue
                ly, ry = traj_at(el_ms() / 1000.0)
                await send_json({
                    "type": "hands", "leftY": ly, "rightY": ry, "handCount": 2,
                    "clientTime": now_ms(), "traceAtMs": el_ms(),
                })
                await asyncio.sleep(1.0 / max(2.0, hands_fps))

        async def recv_loop():
            nonlocal pause_video_until
            while not stop.is_set():
                try:
                    raw = await ws.recv()
                except websockets.ConnectionClosed as e:
                    state["closed"] = {"code": e.code, "reason": e.reason}
                    stop.set()
                    return
                try:
                    msg = json.loads(raw)
                except Exception:
                    continue
                t = msg.get("type")
                if t == "snapshot_challenge":
                    state["challenges"] += 1
                    if state["first_chal"] is None:
                        state["first_chal"] = el_ms()
                    state["chal_times"].append(el_ms())
                    # PRIORITY: pause video+hands FIRST (frees the socket), then
                    # answer immediately. Log local recv->sent latency: it must
                    # stay near 0 -- a climbing value means the upload buffer is
                    # backing up and answers will miss the 1200ms deadline.
                    pause_video_until = time.monotonic() + video_pause_ms / 1000.0
                    _t_recv = time.monotonic()
                    _cid = msg.get("challengeId")
                    # let any in-flight video/hands frame drain off the transport
                    # so the 47KB snapshot rides an empty pipe (cheap; well within
                    # the 1200ms budget on a healthy server)
                    await asyncio.sleep(snap_drain_ms / 1000.0)
                    _sly, _sry = traj_at(el_ms() / 1000.0)
                    await send_json({
                        "type": "snapshot",
                        "challengeId": _cid,
                        "leftY": _sly, "rightY": _sry, "handCount": 2,
                        # current-phase gesture frame: detected anchors == claimed
                        # (_sly,_sry) AND consistent with the live hands stream
                        "image": gesture_frame(_sly, _sry),
                        "clientTime": now_ms(), "traceAtMs": el_ms(),
                    })
                    sent_at[_cid] = time.monotonic()
                    _dt_send = int((time.monotonic() - _t_recv) * 1000)
                    log(f"SNAP-SENT chal#{state['challenges']} @{el_ms()}ms "
                        f"recv->sent={_dt_send}ms deadline={msg.get('deadlineMs')}")
                elif t == "snapshot_result":
                    acc = bool(msg.get("accepted"))
                    if acc:
                        state["accepted"] += 1
                    else:
                        state["rejected"] += 1
                    _cid = msg.get("challengeId")
                    _turn = (int((time.monotonic() - sent_at[_cid]) * 1000)
                             if _cid in sent_at else None)
                    state["snap_results"].append(
                        {"acc": acc, "msg": msg.get("message"), "el": el_ms(),
                         "turn": _turn})
                    log(f"SNAP {'OK' if acc else 'NO'} "
                        f"({state['accepted']}/{state['challenges']}) "
                        f"@{el_ms()}ms turn={_turn}ms {msg.get('message','')}")
                elif t == "verified":
                    state["verified"] = msg
                    log(f"VERIFIED @{el_ms()}ms: {json.dumps(msg)}")
                    stop.set()
                    return
                elif t == "pong":
                    pass
                else:
                    log(f"MSG {t}: {json.dumps(msg)[:200]}")

        async def controller():
            while not stop.is_set():
                if state["finished"]:
                    await asyncio.sleep(0.2)
                    continue
                el = (time.monotonic() - t0)
                # finish only once the WHOLE designed stream has been delivered (so
                # every derived flap is in) AND enough snapshots are accepted.
                stream_in = state["hands_done"] and el >= stream_end_s + 1.0
                ready = (state["accepted"] >= target_snapshots and el >= min_run_s
                         and stream_in)
                timed_out = el >= max_run_s
                if ready or timed_out:
                    state["finished"] = True
                    log(f"FINISH @{int(el*1000)}ms accepted={state['accepted']} "
                        f"hands_sent={state['hands_sent']} hands_done={state['hands_done']} "
                        f"reason={'target' if ready else 'timeout'} "
                        f"score={finish_score}")
                    await send_json({"type": "finish", "score": int(finish_score),
                                     "clientTime": now_ms()})
                await asyncio.sleep(0.25)

        tasks = [asyncio.create_task(video_loop()),
                 asyncio.create_task(hands_loop()),
                 asyncio.create_task(recv_loop()),
                 asyncio.create_task(controller())]
        try:
            # overall wall-clock guard
            await asyncio.wait_for(stop.wait(), timeout=max_run_s + 30)
        except asyncio.TimeoutError:
            state["closed"] = state.get("closed") or {"code": None,
                                                       "reason": "client_timeout"}
        finally:
            stop.set()
            for tk in tasks:
                tk.cancel()
            await asyncio.gather(*tasks, return_exceptions=True)

    if log_path:
        with open(log_path, "w") as f:
            f.write("\n".join(log_lines) + "\n")
            f.write("STATE " + json.dumps({k: v for k, v in state.items()
                                           if k != "welcome"}) + "\n")
    return state


def load_hands_file(path):
    """Load a generate.py hands stream: {hands:[[t,ly,ry],...], ...}. Returns
    (samples sorted by traceAtMs, meta dict)."""
    d = json.load(open(path))
    samples = sorted((int(t), float(ly), float(ry)) for (t, ly, ry) in d["hands"])
    return samples, d


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--connect", action="store_true")
    ap.add_argument("--url", default="wss://six-seven.challs.thinkerpal.me:36767/ws")
    ap.add_argument("--hands-file", required=True,
                    help="generate.py stream, e.g. hands_trace_dt16.json")
    ap.add_argument("--score", type=int, default=67)
    ap.add_argument("--target-snaps", type=int, default=12)
    ap.add_argument("--max-run", type=float, default=120.0)
    ap.add_argument("--min-run", type=float, default=0.0)
    ap.add_argument("--video-fps", type=float, default=10.0)
    ap.add_argument("--hands-fps", type=float, default=10.0)
    ap.add_argument("--snap-drain-ms", type=float, default=120.0)
    ap.add_argument("--log", default="")
    args = ap.parse_args()

    hands_stream, meta = load_hands_file(args.hands_file)
    load_trajectory(hands_stream)
    stream_end_s = (hands_stream[-1][0] / 1000.0) if hands_stream else 0.0
    print(f"LOADED {args.hands_file}: {len(hands_stream)} hands samples, "
          f"end={stream_end_s:.1f}s, target n_flaps={meta.get('n_flaps')}, "
          f"dt={meta.get('dt')}, warmup={meta.get('warmup_ms')}ms")
    if not args.connect:
        print("Refusing to connect without --connect.")
        return

    res = asyncio.run(play(
        args.url, hands_stream, stream_end_s=stream_end_s, finish_score=args.score,
        target_snapshots=args.target_snaps, max_run_s=args.max_run,
        min_run_s=args.min_run, video_fps=args.video_fps,
        hands_fps=args.hands_fps, snap_drain_ms=args.snap_drain_ms,
        log_path=(args.log or None)))
    summ = {k: v for k, v in res.items() if k not in ("welcome",)}
    # trim verbose lists
    summ["n_snap_results"] = len(summ.get("snap_results", []))
    summ.pop("snap_results", None)
    print("RESULT_JSON " + json.dumps(summ))


if __name__ == "__main__":
    main()
