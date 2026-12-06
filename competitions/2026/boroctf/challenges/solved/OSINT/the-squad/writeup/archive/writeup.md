# The Squad · OSINT · 100 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `boroCTF{KyteBytes}`

## Challenge

> What is the name of the team that organized boroCTF?

No handout. No remote service. Pure description-only OSINT.

## Recon

The challenge gives a single sentence asking for the name of the organising team behind boroCTF. There are no files to examine. The attack surface is open-source intelligence — public records of the event.

BoroCTF 2026 is a registered CTFtime event (event ID 3309), so CTFtime is the natural authoritative source for organiser metadata.

## Vulnerability / key insight

This is a **CTFtime organiser lookup** — the most straightforward OSINT pattern for CTF events. CTFtime records:

- The **event page** (`/event/<id>/`) lists the organising team with a link to their team profile.
- The **team page** (`/team/<id>/`) shows the canonical team name exactly as submitted.

Because the flag format is `boroCTF{<answer>}` and the challenge asks for a team *name* (a proper noun), capitalisation matters. Reading it directly off CTFtime avoids casing ambiguity.

General lesson: **for any CTF hosted on CTFtime, the organiser team name is one hop away** — search the event by name or year, then read the "Event organizers" field. This is faster and more reliable than web searches or the event's own site (which may 403 headless fetches).

## Exploitation

Manual lookup — no script required.

1. Navigate to [CTFtime event 3309](https://ctftime.org/event/3309/) — the boroCTF 2026 event page.
2. The "Event organizers" section lists the team **KyteBytes** with a link to `/team/424457`.
3. Confirm on the [team page](https://ctftime.org/team/424457): canonical name = **KyteBytes** (exact casing).
4. Wrap in the flag format: `boroCTF{KyteBytes}`.

No tooling beyond a browser was needed. The boroCTF site itself returned 403 to automated requests, but CTFtime is the authoritative public record.

## Flag & lesson

```
boroCTF{KyteBytes}
```

The whole challenge resolves in under a minute once you know that CTFtime stores organiser team names canonically. For any "who organised this CTF?" OSINT question, go to CTFtime first — the event page's organiser field is the ground truth.
