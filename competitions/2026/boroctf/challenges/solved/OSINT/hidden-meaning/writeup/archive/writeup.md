# Hidden Meaning · OSINT · 100 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `boroCTF{pumped_up_kicks}`

## Challenge

No handout, no remote service. Pure knowledge/OSINT puzzle. The challenge prompt:

> I really used to love this one song, but I forgot the name. All I remember is that it had a SUPER dark message and it came out maybe around 10-15 years ago? Now that I think about it, I think it was something about running? Flag format: boroCTF{song\_name}

## Recon

Three constraints extracted from the prompt:

1. **Release date:** "10-15 years ago" relative to 2026 → roughly 2011–2016.
2. **Theme:** "SUPER dark message" — the song's lyrical content is notably sinister or disturbing despite popular appeal.
3. **Running:** the song is "something about running" — running features prominently in the lyrics or hook.

No files to examine; the solve is purely knowledge-based song identification from these clues.

## Vulnerability / key insight

This is a **lyrical-subtext OSINT** puzzle: the challenge author is referencing a well-known song whose cheerful/upbeat presentation conceals a deeply dark lyrical message — a classic mismatch of tone and content. Knowing that category of songs narrows the field immediately. The additional "running" clue is decisive.

**"Pumped Up Kicks" by Foster the People** (debut single September 2010, mainstream breakout 2011) is the canonical answer:

- **Age:** ~15 years from 2026 — squarely in the "10-15 years ago" window.
- **Dark message:** The song is written from the perspective of a disturbed youth fantasising about gun violence / a school shooting. The upbeat indie-pop production famously masked the content; many listeners sang along without registering the subject matter. This is one of the most widely cited examples of a pop song with a hidden dark message.
- **Running:** The chorus is explicit — *"All the other kids with the pumped up kicks / You'd better run, better run, outrun my gun / You'd better run, better run, faster than my bullet."* Running is the central hook.

All three constraints are satisfied unambiguously. There is effectively no competing candidate.

## Exploitation

This is a manual OSINT / knowledge puzzle — no scripting required.

Steps to arrive at the answer:

1. Parse the three clues: era (~2011–2016), dark hidden message, running theme.
2. Recall or search for "upbeat pop song dark message running" → "Pumped Up Kicks" surfaces immediately across music trivia sources, Wikipedia, and SongFacts.
3. Verify against all three constraints (all satisfied).
4. Apply the flag format: `boroCTF{song_name}` with the title lowercased, spaces replaced by underscores → `pumped_up_kicks`.
5. Submit `boroCTF{pumped_up_kicks}`.

Reference sources used during solve:
- [en.wikipedia.org/wiki/Pumped\_Up\_Kicks](https://en.wikipedia.org/wiki/Pumped_Up_Kicks)
- [songfacts.com/facts/foster-the-people/pumped-up-kicks](https://www.songfacts.com/facts/foster-the-people/pumped-up-kicks)

## Flag & lesson

```
boroCTF{pumped_up_kicks}
```

**Why it worked:** The puzzle relies on cultural knowledge of a specific widely-known song whose fame is partly *because* of the tonal contrast (cheerful melody, disturbing lyrics). The "running" clue in the chorus is the decisive tell — it is not generic; it directly quotes the hook. For this class of OSINT song puzzles: enumerate the constraints explicitly (era, mood/theme, lyrical keyword), then search or recall; verify each constraint before committing to the answer and applying the flag format.

**Lesson — OSINT song-ID puzzles:** extract all constraints from the prompt (release era, lyrical keyword, mood/notoriety), evaluate each candidate against *all* constraints simultaneously, and confirm via a reputable source before formatting the flag. A well-known "cheerful melody, dark lyrics" song is a high-signal archetype worth remembering.
