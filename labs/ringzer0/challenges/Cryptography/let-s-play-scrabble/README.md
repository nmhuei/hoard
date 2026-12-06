# Let's Play Scrabble!  ·  3 points  ·  Cryptography

## Challenge
RingZer0 practice challenge — **Cryptography**, worth **3** points · author **Madness**. [Challenge page](https://ringzer0ctf.com/challenges/300) (login required).

> Let's Play Scrabble! Download the file MD5 sum: 44479a2a71d33c7db1e676fb39d0ec1a

## Handout
```
handout/
└── 44479a2a71d33c7db1e676fb39d0ec1a.zip
```

## Analysis
- Codex attempt 01 found the listed ZIP is absent locally. Public RingZer0 API confirms metadata and writeup IDs but not the challenge file/content; authenticated intake is needed.
- Public profile metadata exposes special-mention writeup filenames for ch300 (`ch300.py`, `dysleixa_300.py`, `Lets_Play_Scrabble_Towel.pdf`, `Writeup-300-Scrabble.pdf`) and related ch301 (`scrabble_solver.py`), suggesting a scripted Scrabble-score solver, but not the ciphertext/word list itself.

## Dead ends
- Unauthenticated recovery of the MD5-named ZIP, challenge page, writeup path variants, public search/code-search, and Internet Archive did not recover the ciphertext/handout.
- Codex attempt 01 could not use authenticated intake: Chrome connector reported extension unavailable, computer-use screen capture failed, Chrome AppleScript landed on `/login`, JavaScript-from-AppleEvents is disabled, and no `RINGZERO_COOKIE`/`PHPSESSID` env var is set.
- Common Crawl lookups for the MD5, ch300/ch301 solver filenames, and writeup URLs found only redirect captures of gated RingZer0 writeup pages, not content.
