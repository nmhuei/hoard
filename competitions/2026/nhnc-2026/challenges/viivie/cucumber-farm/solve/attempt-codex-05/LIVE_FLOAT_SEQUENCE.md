# cucumber-farm float lane live sequence

Run from the challenge root with a fresh game host:

```sh
solve/attempt-codex-05/operator_live_float_run.sh http://<fresh-instance>.chal3.teagod.tech:8001/ CDX05_FLOAT_VERIFY
```

Or try the gitignored stored-token instancer path:

```sh
solve/attempt-codex-05/stored_token_float_run.sh CDX05_FLOAT_VERIFY
```

The script writes a full trace under `solve/attempt-codex-05/float-probe-output/<timestamp>/`.

## Ordered requests

1. `GET /api/state`
   - Capture `actionToken`, `cc_session`, `state.cucumbers`, `state.cps`, and `flag-cucumber.canBuy`.
2. `POST /api/buy-consumable {"id":"flag-cucumber"}`
   - Negative tell at low balance: JSON error `小黃瓜不足。`.
3. `POST /api/redeem-code {"code":"WELCOME"}`
   - Expected balance starts near `10000`.
4. Greedy buy affordable CPS path:
   - `POST /api/buy-badge {"id":"water-badge"}`
   - repeated `POST /api/buy-upgrade {"id":"sprinkler"}`
   - extra affordable `water-badge`, `basket`, `gloves`, `seed-pouch` buys.
5. `POST /api/save`, sleep 3s, then repeatedly `POST /api/load` with the same `.bak`.
   - Positive tell: same signed blob credits repeatedly/cumulatively.
   - Negative tell: returned balance is only base save plus elapsed-time credit.
6. Event persistence loop:
   - `POST /api/trigger-event {"id":"boom"}`
   - `POST /api/trigger-event {"id":"rain"}`
   - `POST /api/save`
   - sleep 3s
   - `POST /api/load` with that `.bak`
   - Positive tell: stored `state.cps` or next offline credit grows by about `20x` each cycle.
   - Negative tell: `activeEvents` disappear and `state.cps` returns to base after load.
7. Pathology checks:
   - `POST /api/trigger-event {"id":"hacker"}`
   - `POST /api/trigger-event {"id":"tired-hands"}`
   - `POST /api/trigger-event {"id":"cat-keyboard"}`
   - several `POST /api/click`
   - Positive tell: JSON serializes `Infinity` or `NaN` in `cucumbers`, `cps`, or related float fields.
8. If non-finite balance appears, immediately retry:
   - `POST /api/buy-consumable {"id":"flag-cucumber"}`
   - Positive tell: response or next `/api/state` contains `NHNC{...}`, `grey{...}`, `revealFlag`, or `flag-cucumber.count > 0`.

## Offline math

`float_lane_model.py` estimates that with a WELCOME-funded CPS base near `63.6`, a real persistent `boom*rain = 20x` stored-CPS bug would reach a `1e20`-scale offline credit in about 14 cycles and double overflow in about 236 cycles. Without stored multiplier persistence or cumulative same-blob credit, this route does not reach the flag cost.
