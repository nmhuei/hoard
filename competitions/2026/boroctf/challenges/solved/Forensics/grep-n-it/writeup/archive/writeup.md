# Grep'n it · Forensics · 100 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `boroCTF{G63p_G0d}`

## Challenge

> I lost my flag in a stockpile of fake flags :(. Can you help me find it?

Offline challenge — no remote service. Single handout file: `chal`.

## Recon

`file handout/chal` → ASCII text file, 225 663 bytes, 10 746 lines.

Every line is a decoy flag in the form `fakeCTF{...}`. One line contains the real flag in the competition's actual format `boroCTF{...}`.

```
$ wc -l handout/chal
10746 handout/chal
$ head -3 handout/chal
fakeCTF{...}
fakeCTF{...}
fakeCTF{...}
```

## Vulnerability / key insight

The challenge is a **needle-in-a-haystack text search**. All decoy lines share a common prefix (`fakeCTF{`); the one real flag uses a *different* prefix (`boroCTF{`) that matches the competition's flag format.

General technique: when a file contains many near-identical lines with one anomaly, two complementary `grep` strategies work:

1. **Positive match** — search for the expected real-flag prefix: `grep "boroCTF"` returns only lines that contain it.
2. **Negative match** — invert the decoy pattern: `grep -v "^fakeCTF{"` returns everything that does *not* start with the decoy prefix.

Both collapse $O(10^4)$ lines to exactly one. No scripting, no binary analysis — pure text pattern matching.

## Exploitation

```bash
# Positive match — find the real flag format
grep -a "boroCTF" handout/chal
# -> boroCTF{G63p_G0d}

# Equivalent negative match
grep -av "^fakeCTF{" handout/chal
# -> boroCTF{G63p_G0d}
```

The `-a` flag tells `grep` to treat the file as text (safe guard in case the file is seen as binary). Either command returns exactly one line.

Self-verification:

```bash
grep -c "boroCTF" handout/chal      # -> 1  (exactly one match)
grep -o "boroCTF{[^}]*}" handout/chal | wc -c   # flag string length = 17 chars + newline
```

Result: one occurrence, `boroCTF{G63p_G0d}`, length 17. No other anomalous lines.

No solve script required — the extraction is a single shell one-liner.

## Flag & lesson

```
boroCTF{G63p_G0d}
```

**Lesson:** when all decoys share a common prefix and the real target uses a different one, `grep` on the unique prefix (or `grep -v` on the common prefix) trivially isolates the answer. Recognising the distinguishing property of the real item — even under $10^4$ decoys — makes the problem $O(1)$ in thinking effort. The challenge name itself (`Grep'n it`) is the hint.
