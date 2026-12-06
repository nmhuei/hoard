# Boro Hero · OSINT · 100 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `boroCTF{bruce_springsteen}`

## Challenge

> This famous Freehold High School alum skipped his graduation and became a best-selling artist.
>
> Flag Format: `boroCTF{first_last}`

No handout files, no remote service — pure description-only OSINT.

## Recon

The challenge gives a single biographical clue with three anchors:

1. Attended **Freehold High School** (Freehold Borough, New Jersey).
2. **Skipped his graduation ceremony**.
3. Became a **best-selling recording artist**.

No files to examine; the attack surface is entirely web research.

## Vulnerability / key insight

This is a **trivia/biographical OSINT** pattern: the organiser constructs a clue from a small
set of verifiable public facts that, taken together, uniquely identify one person. The technique
is to decompose the clue into orthogonal anchors and verify each independently — if all anchors
converge on the same name, you have the answer.

Key anchors and their resolution:

| Anchor | Finding |
|---|---|
| Freehold High School notable alumni | Bruce Springsteen (class of 1967) |
| Skipped graduation | Springsteen spent graduation day in Greenwich Village, NYC |
| Best-selling artist | "The Boss" — one of the world's top-selling recording artists |

The triple coincidence is unique: no other Freehold High School alumnus satisfies all three
constraints. The flag format `boroCTF{first_last}` plus `bruce springsteen` → underscores
replacing the space → `bruce_springsteen`.

Sources: Wikipedia (Freehold High School, Bruce Springsteen); multiple music-history and
Springsteen biography references confirm the graduation anecdote.

## Exploitation

1. Search for "Freehold High School famous alumni" — Bruce Springsteen surfaces immediately.
2. Confirm the graduation anecdote: Springsteen is widely documented as having skipped his
   1967 graduation ceremony (attending a music event in New York instead).
3. Confirm best-selling artist status: Springsteen has sold over 150 million records worldwide.
4. Apply the flag format: `boroCTF{first_last}` = `boroCTF{bruce_springsteen}`.

No script required — this is a manual web-research solve.

## Flag & lesson

```
boroCTF{bruce_springsteen}
```

**Lesson:** Decompose trivia clues into independent verifiable anchors and require that all of
them converge. One matching anchor is not enough — "famous Freehold alum" alone would name
several people; the graduation-skip detail is the discriminating filter that collapses it to one
answer. For competitive OSINT: rank anchors by specificity (rare details > common facts) and
start with the most restrictive one.
