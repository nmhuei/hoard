# Go Knicks! · OSINT · 100 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `boroCTF{Edward_Marvin_Cooper_6'8"_Diedrich_Utah}`

## Challenge

Pure offline OSINT — no handout, no remote service. The challenge asks four distinct Knicks-history trivia questions and instructs you to concatenate the answers into a single flag string:

> In 1971, a man famous for casting theatrical whammies on opposing teams followed his favorite player to New York, eventually getting his hexes banned by the Knicks' front office. Find the full birth name of the man who cast these 'whammies' (First, Middle, Last). The Knicks played in the very first BAA (now NBA) game in 1946. What was the exact height (in feet and inches, format: X'Y") that guaranteed a fan free admission to that specific inaugural game? The team's Knickerbocker moniker originates from a pseudonym used by Washington Irving for his 1809 book. What is the first name of this fictional author? In 1947, the Knicks drafted the league's very first non-white player. What university did he attend?
>
> Example Format: `boroCTF{John_Jacob_Jingleheimer_6'9"_Rip_Rutgers}`

Flag format: `boroCTF{First_Middle_Last_X'Y"_PseudonymFirstName_University}`

## Recon

No files to examine. The challenge is pure web/archive OSINT across four independent sub-questions, each answerable from public sports-history records. The approach: answer each sub-question independently, then slot the answers into the example format.

## Vulnerability / key insight

This is a **multi-part OSINT enumeration** problem: each sub-question is a pivot from a well-known historical fact to a specific detail (a legal name, a measurement, a pseudonym's first name, a university). The general technique is:

1. Identify the pivot fact (the famous event, person, or pseudonym).
2. Find the primary source (contemporary newspaper caption, official NBA records, published book title page, draft records).
3. Extract the exact detail the question asks for — not the colloquial shorthand (e.g., "Dancing Harry", not his surname only).

Cross-verifying the exact phrasing against the example format (three-part name, `X'Y"` notation, first-name only, university name) keeps you from including extra words.

## Exploitation (step by step)

### Sub-question 1 — the "whammy" man

The "whammy" man who followed Earl Monroe from Baltimore to New York in 1971 was a fan nicknamed **"Dancing Harry"**. He would perform theatrical hexes on opposing teams and his courtside antics were eventually banned by the Knicks' front office.

Primary sources (Baltimore Sun archives, Alamy photo caption) give his legal full name as **Edward Marvin Cooper**.

Answer component: `Edward_Marvin_Cooper`

### Sub-question 2 — height for free admission at the inaugural BAA game

The first BAA (now NBA) game was played on **1 November 1946**: the New York Knicks at the Toronto Huskies. The Huskies offered free admission to any fan taller than their tallest player. That player was **George Nostrand**, listed at **6 ft 8 in**.

Answer component: `6'8"`

### Sub-question 3 — first name of Washington Irving's fictional author

Washington Irving published his 1809 satirical history of New York under the pen name **Diedrich Knickerbocker**. The "Knickerbocker" team moniker traces directly to this fictional character. The question asks for the **first name** of the pseudonymous author.

Answer component: `Diedrich`

### Sub-question 4 — university of the first non-white NBA draftee

**Wataru "Wat" Misaka** was drafted by the New York Knicks in 1947 — the first non-white player drafted in what became the NBA. He attended the **University of Utah**.

Answer component: `Utah`

### Assembly

Slot all four answers into the template:

```
boroCTF{Edward_Marvin_Cooper_6'8"_Diedrich_Utah}
```

No script needed — this is a manual research solve. The flag was submitted directly.

## Flag & lesson

```
boroCTF{Edward_Marvin_Cooper_6'8"_Diedrich_Utah}
```

**Why it worked:** each sub-question has exactly one defensible answer from primary sources; the difficulty is locating the *precise detail* (a three-part legal name vs a nickname, the exact height threshold, the first name of a pseudonym). The general OSINT lesson: resolve the famous shorthand (nickname, event description) to the primary source first, then extract the exact field the question specifies — don't answer from the colloquial form alone.

**Residual ambiguity noted:** sources disagreed on whether "Dancing Harry"'s middle name was Marvin; a minority of sources list him as simply Edward Cooper. The three-part `Edward_Marvin_Cooper` form is what the accepted flag contains.
