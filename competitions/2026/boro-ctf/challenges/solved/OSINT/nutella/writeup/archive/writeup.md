# Nutella · OSINT · 200 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `boroCTF{Brian_Bergen_hazelnut}`

## Challenge

> This person didn't seem very happy when a bill was introduced making this certain nut the State Nut.
>
> Flag format: `boroCTF{Solarity_Py_peanut}`

Remote: None (offline, web-OSINT).

## Recon

The challenge is pure OSINT — no handout files. Two things need resolving:

1. **Which nut / which bill** — a US state-nut designation bill that fits the competition's June-2026 timing.
2. **Which person** — whoever was publicly, noticeably unhappy about it.

The title "Nutella" is the first clue: Nutella is a hazelnut-chocolate spread. The title points directly at **hazelnut**.

## Vulnerability / key insight

**CTF OSINT principle: the challenge title is often the first clue, not flavour text.** "Nutella" encodes the answer to *which nut* (hazelnut) in a way that requires one step of reasoning (Nutella → hazelnut). This is a common OSINT design pattern: a product-name or brand reference that resolves unambiguously to a single item.

From there, the task is a current-events lookup — find the recent hazelnut State-Nut bill and the legislator who complained loudest on the floor. The flag-format example (`boroCTF{Solarity_Py_peanut}`) signals a three-token structure: `{<First>_<Last>_<nut>}`, where the nut token is the state-nut in question and the name tokens identify the unhappy legislator.

## Exploitation (step-by-step OSINT path)

### Step 1 — decode the title

"Nutella" → Nutella is made of hazelnuts → the nut in question is **hazelnut**.

### Step 2 — find the bill

Search for a 2026 US state-nut hazelnut bill. The New Jersey 2026 legislative session produced:

- **NJ Assembly A3392** — designates hazelnut the official State Nut of New Jersey (companion Senate bill S4593, introduced by Sen. Andrew Zwicker, D-16).
- The bill was engrossed and advanced on the Assembly floor around **2026-06-11**, precisely during BoroCTF's competition window (Sat 13 Jun – Tue 16 Jun GMT+8).
- The rationale: Rutgers University developed blight-resistant hazelnut varieties (Raritan, Somerset, Monmouth, Hunterdon cultivars) native to NJ.

### Step 3 — identify "this person"

NJ Assembly Republicans mocked the bill on the floor in what press coverage called "**NutCon 2026**". Multiple opponents were named in news coverage (shorenewsnetwork.com, sojo1049.com):

- **Assemblyman Brian Bergen (R, District 26, Denville)** — the strongest fit. He opened his floor remarks with *"I can't believe we're about to do this"* and called the idea **"moronic"** (the Assembly chair was then forced to distinguish "morons vs moronic"). Bergen is documented as the loudest, most publicly unhappy critic.
- Others who mocked it: Asw. Dawn Fantasia, Asw. Aura K. Dunn, Asm. Gregory Myhre, Asm. Paul Kanitra — but Bergen's quotes were most prominent in coverage.

Bergen's social media: X `@votebergen`, Facebook `@AsmBergen`.

### Step 4 — assemble the flag

Flag structure from the example: `boroCTF{<First>_<Last>_<nut>}`

- First: `Brian`
- Last: `Bergen`
- Nut: `hazelnut`

Candidate: `boroCTF{Brian_Bergen_hazelnut}`

### Step 5 — verify

Submitted to CTFd (`POST /api/v1/challenges/attempt`) — platform returned **correct**.

Note: the first attempt tried `Lance_Harris_pecan` (targeting Louisiana HB368, a pecan state-nut bill) — that was **incorrect**. The NJ hazelnut bill is the right one, confirmed by timing and the challenge title decode.

## Flag & lesson

```
boroCTF{Brian_Bergen_hazelnut}
```

**Lesson:** In OSINT challenges, the challenge *title* is primary evidence — decode it before searching. Here, "Nutella" → hazelnut collapsed a potentially wide search space into a single nut. The flag-format example reveals token structure. From there, a current-events news search for the state-nut bill + its most publicly unhappy critic gives the full answer. When multiple legislators complained, pick the one whose quotes dominate the press coverage.
