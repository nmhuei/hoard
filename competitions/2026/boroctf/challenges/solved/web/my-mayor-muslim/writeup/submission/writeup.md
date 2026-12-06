# My Mayor Muslim... — web — 200 pts

**Flag:** `boroCTF{KN!CK5_1N_5555!!!!!}`

## 1. Solve script
`solve/race44.py` — asyncio + httpx (HTTP/2) script that climbs to score 44, then bursts 50 concurrent shoots to race the approaching-45 rig.

## 2. TL;DR — vuln + how to solve (≤100 words)
A basketball game awards the flag when score ≥ 45. Each shoot adds +2, but a rig guard resets score to 0 whenever score ≥ 44, making 45 seem unreachable. The guard is non-atomic: a TOCTOU race at score 44 lets concurrent requests bypass it and write 46, which satisfies the ≥ 45 win check. Solution: climb to 44 with timed sequential shoots, then burst ~50 HTTP/2 multiplexed requests simultaneously — one slips the guard and returns the flag.

## 3. Model used + how long it took
Model: Claude Opus 4.8 (1M context). Two attempt sessions — attempt 1 (~30 min, ruled out sequential approaches); attempt 2 (~15 min, identified TOCTOU at exactly score 44 and reproduced the flag twice).

## 4. Steering / particular prompts
The key reframe between attempts: "race AT 44, not from 42; note the win check is ≥ 45 so 46 also wins." Attempt 1 raced from 42 (max stored = 44 via lost-update), never considered 46 as a valid win. Switching the burst timing to score = 44 and using HTTP/2 multiplexing for tighter concurrency unlocked the race.
