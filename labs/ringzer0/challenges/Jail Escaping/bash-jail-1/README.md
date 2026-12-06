# Bash Jail 1  ·  1 point  ·  Jail Escaping

## Challenge
RingZer0 practice challenge — **Jail Escaping**, worth **1** point · author **Mr.Un1k0d3r**. [Challenge page](https://ringzer0ctf.com/challenges/218) (login required).

> User: level1 Password: level1 ssh challenges.ringzer0ctf.com port 10218

Connect / go to:
- https://ringzer0ctf.com/ssh://challenges.ringzer0ctf.com:10218

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- `attempt-codex-01`: SSH jail source is `read input; output=\`$input\``. Direct stdout is swallowed, but starting `sh` gives an interactive child shell; inside that shell, `cat /home/level1/flag.txt >&2` emits the flag on stderr.
- Candidate flag recovered and nonce-reproduced: `FLAG-U96l4k6m72a051GgE5EN0rA85499172K`. Status remains `solving` until RingZer0 browser submission confirms it.

## Dead ends
- Direct jail input `cat flag.txt >&2` fails because redirection syntax introduced through `$input` is not reparsed by the outer shell; `cat` treats `>&2` as a literal filename.
