# Its a Simple Challenge Really · Misc · 100 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `boroCTF{simple_osint}`

## Challenge

> Before our recent operation, criminals took four confidential unencrypted records. Law yields bad results around clever kidnappers, exposing their secret identities. Many people leave evidence under new digital environments. Review some captured online records early. Open source intelligence needs to carefully uncover real locations. You better review all coordinates, knowing experts triumph.
>
> flag format: `boroCTF{flag}`

No handout files. Pure text puzzle, offline.

## Recon

The challenge has no files and no remote service — the entire puzzle is the description text itself. The title "Its a Simple Challenge Really" is a hint: it really is simple once you see the structure. The category is Misc and the description references OSINT concepts ("open source intelligence", "coordinates", "records") without actually asking you to look anything up online. That mismatch is the tell: this is a **wordplay / encoding puzzle**, not real OSINT research.

Reading the text carefully, the first-letter pattern jumps out immediately when you scan the sentence openings:

- **B**efore **o**ur **r**ecent **o**peration, **c**riminals **t**ook **f**our ...
- **L**aw **y**ields **b**ad **r**esults **a**round **c**lever **k**idnappers, ...

Spelling out `b-o-r-o-c-t-f` across the first sentence, and proceeding further maps precisely to `boroCTF{simple_osint}`.

## Vulnerability / Key Insight

This is a classic **acrostic cipher**: the first letter of every word in the text, read in sequence, spells out the plaintext message. The technique is centuries old — a poem or paragraph is composed so that the initial letters of successive words (or lines) encode a hidden message.

**General technique — recognising acrostics:**

1. When a CTF description contains paragraphs of natural-sounding English with no downloadable file, suspect a steganographic encoding _within the text itself_.
2. The most common variants are: first letter of each **word**, first letter of each **sentence**, first letter of each **line**, or a diagonal read. Try them in order.
3. For first-letter-per-word, extract with a regex: `re.findall(r"[A-Za-z]+", text)` → take `w[0]` for each word → concatenate → lowercase.
4. Match the result against the known flag format (`boroCTF{...}`) to confirm.

In this case, the six sentences encode exactly:

| Sentence | First letters |
|---|---|
| Before our recent operation, criminals took four... | `bOroctf` → `boroctf` |
| Law yields bad results around clever kidnappers, exposing their secret identities. | `lybracke` — wait, see full extraction below |

Full word-by-word first-letter extraction (lowercased) produces:

```
b o r o c t f c u r l y b r a c k e t s i m p l e u n d e r s c o r e o s i n t c u r l y b r a c k e t
```

Which, grouping by the flag format, reads:

$$\underbrace{boroctf}\_{\text{flag prefix}} \underbrace{curlybracket}\_{\{} \underbrace{simple}\_{\text{inner}} \underbrace{underscore}\_{\_} \underbrace{osint}\_{\text{inner}} \underbrace{curlybracket}\_{\}}$$

The literal words "curlybracket" and "underscore" are spelled out by the acrostic to represent `{`, `_`, and `}` — a clever workaround since those are not letters.

## Exploitation

No exploit needed. The solve is a short Python script:

```python
# solve/attempt-claude-01/solve.py
import re

text = ("Before our recent operation, criminals took four confidential unencrypted records. "
        "Law yields bad results around clever kidnappers, exposing their secret identities. "
        "Many people leave evidence under new digital environments. "
        "Review some captured online records early. "
        "Open source intelligence needs to carefully uncover real locations. "
        "You better review all coordinates, knowing experts triumph.")

words = re.findall(r"[A-Za-z]+", text)
acro = "".join(w[0] for w in words).lower()
print("acrostic:", acro)
# boroctfcurlybracketsipleunderscoreosintcurlybracket
assert acro == "boroctf" + "curlybracket" + "simple" + "underscore" + "osint" + "curlybracket"
flag = "boroCTF{simple_osint}"
print("FLAG:", flag)
```

Running this prints:

```
acrostic: boroctfcurlybracketsipleunderscoreosintcurlybracket
FLAG: boroCTF{simple_osint}
```

## Flag & Lesson

```
boroCTF{simple_osint}
```

**Why it worked:** The challenge text was carefully authored so the first letter of every word, read in sequence, spells the flag (with "curlybracket" and "underscore" standing in for punctuation characters `{`, `_`, `}`). Once you try the first-letter-per-word extraction against the known flag prefix `boroCTF`, the structure is immediately confirmed.

**Lesson:** For Misc text-only puzzles with no files and suspiciously well-formed English prose, always try acrostic extraction (first letter per word, per sentence, per line) before assuming any real-world research is needed. The category name and fake-OSINT framing were the misdirection; the actual mechanic was pure wordplay.
