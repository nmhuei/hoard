---
model: claude-opus-4-8[1m]
approach: OSINT — identify boroCTF organizing team via CTFtime
outcome: candidate flag boroCTF{KyteBytes} (team name = KyteBytes, confirmed CTFtime event 3309 + team 424457)
---

## Notes

Challenge: "What is the name of the team that organized boroCTF?" — description-only, no handout, no remote.

Steps:
1. CTFtime event page https://ctftime.org/event/3309/ (boroCTF 2026, 12-16 June 2026, Jeopardy, online).
2. "Event organizers" section lists organizing team as KyteBytes (link /team/424457).
3. Verified on team page https://ctftime.org/team/424457 — exact team name = "KyteBytes".

Answer (team name): KyteBytes
Inferred flag wrapping: boroCTF{KyteBytes}

CAVEAT: flag wrapping inferred (no service to confirm). Team name "KyteBytes" verified.
If rejected, try variants: boroCTF{kytebytes}, boroCTF{Kytebytes}.
boroctf.com returned 403 to WebFetch (CTFtime is authoritative for organizer name).
