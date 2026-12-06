# Wait a minute  (Misc — 100)

**Flag:** `grey{9eT_i7_h0w_Y0u_1iv3_1t_10_t0E5_iN_wH3n_We_5t4nDin_0n_Bu5Ine5S}`

## 1. Solve script
- `exploit.py` — the final one-shot solver: connects to `challs.nusgreyhats.org:36267`, sends the single golfed escape expression (walrus-binds the real builtins dict via `os._wrap_close.__init__.__builtins__`, chr-builds `'open'`, reads `flag.txt`), and regexes out the flag.
- `client.py` — the live enumeration client used to map the jail (banner read + one-line-per-connection sender) that characterized the eval-mode/blacklist/comma-filter/length-cap restrictions.

## 2. TL;DR — vulnerability & solution
An `eval`-mode pyjail with builtins stripped (`__builtins__` is empty), a substring blacklist (`import open eval os sys globals getattr` …), a comma filter, and a ~166-char length cap. Because `__globals__` and `getattr` are blocked, builtins are recovered from a module-defined function's populated `.__builtins__`: `().__class__.__base__.__subclasses__()[156]` (`os._wrap_close`) `.__init__.__builtins__`. A literal key `['chr']` bootstraps `chr`, which builds `'open'` from ordinals. Walrus + `and` chains it all into one 136-char expression reading `flag.txt`.

## 3. Model & time
Solved with **Claude Opus** — roughly **18 minutes** of live solving.

## 4. Steering / prompts (chain-of-thought)
- "Service was RST earlier — build a poller that exits the moment port 36267 opens, then enumerate; don't burn the cap on guesses."
- "Map every restriction first, one test per connection: confirm eval-only, `len(__builtins__)==0`, the substring blacklist, and the comma trip — measure the exact length cap by binary search before writing any payload."
- "`__globals__` and `getattr` are both blacklisted — wait a minute, that kills the standard escape. Is there a getattr/globals-free way to reach real builtins?"
- "Yes: a module-defined function carries a populated `.__builtins__`. Walk `object.__subclasses__()` for one (`os._wrap_close`); confirm its index on this deploy is 156."
- "Now golf it under 165 chars: walrus-bind B and c, chr-encode only the blocked word `'open'`, pass `'flag.txt'` literally — read it 3× to pin the flag."
