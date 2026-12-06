# Wait a minute  ·  Misc

## Challenge
> Isn't this just another pyjail?? Tsk tsk tsk... such low-effort work...

Connection: `nc challs.nusgreyhats.org 36267`

## Handout

_(no distributed files)_

## Analysis
- `eval`-mode, single expression; builtins stripped (`__builtins__` == empty dict).
- Substring blacklist: `import open eval exec compile os sys globals getattr for` (collateral: `system`→sys, `popen`→open, `__globals__`→globals, `getattribute`→getattr).
- "Invalid characters used" filter (`,` trips it) → avoid commas.
- Input length cap ~166 chars ("Input is too long" at len ≥ 170).

## Dead ends
- Service was DOWN for ~1h after intake (port 36267 RST); came up ~13:02 GMT+8.
- Earlier intake mis-attached `artifact.pcap` here — that belongs to APTV3R4 (#21).
