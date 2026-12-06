# Its a Simple Challenge Really — Misc — 100 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{simple_osint}`

## 1. Solve script

`solve/solve.py` — extracts the first letter of every word in the challenge description, lowercases the result, and reads the acrostic directly as the flag.

## 2. TL;DR — vuln + how to solve (≤100 words)

The challenge description is an acrostic: the first letter of every word in the paragraph, read in sequence, spells `boroctfcurlybracketsipleunderscoreosintcurlybracket`. The words "curlybracket" and "underscore" are spelled out to represent `{`, `_`, and `}` since those characters are not letters. Extracting first letters with a regex (`re.findall(r"[A-Za-z]+", text)`, take `w[0]` each, join, lowercase) immediately yields the flag `boroCTF{simple_osint}`. No external OSINT required.

## 3. Model used + how long it took

Model: Claude Sonnet 4.6. Time: ~5 min.

## 4. Steering / particular prompts (chain of thought)

Recognised the mismatch: Misc category, OSINT-flavoured prose, but no file and no service. Tried first-letter-per-word acrostic immediately after noticing the first sentence starts `B o r o c t f ...`. Confirmed the full extraction matched the flag format; script asserts the exact acrostic string then prints the flag.
