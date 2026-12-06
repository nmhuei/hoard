# A Cabin Worth

| Property | Value |
| :--- | :--- |
| **Category** | `Forensics` |
| **Points** | `100` |
| **Solves** | 64 |

## 📝 Description

┌─────────────────────────────────────────────────────────────────┐
 │  SEANCE.EXE ─── CASE-FILE TERMINAL ────── VOL 004 :: MRK-14     │
 └─────────────────────────────────────────────────────────────────┘
FOR-100/WAVE-02 :: A-CABIN-WORTH
CHANNEL OPEN
A Cabin Worth
Well, looks like you stepped in it this time, Gumshoe. You thought you had a simple job and now you're in the middle of a disappearance. Elena M. What's clear is that -someone- doesn't want her found. Maybe she ran off on her own because she couldn't take the pressure, but the fact that someone is trying to cover their tracks means you better be ready for anything.
Someone deleted the evidence.
Or at least, that's what the database says.
You're given a SQLite database that appears to be clean—but databases have memories, and sometimes the past lingers in places nobody thought to check.
If something was deleted, where did it go before it was truly gone?
Dig into the database's supporting files and see what the application forgot to forget.
SUBJECT: E. MARCHETTI  |  ARTIFACT: joplin-data-directory  |  POST-MORTEM: intact
::
The subject's laptop was imaged while Joplin was still running.
::
The visible notes do not match Rennick's account of what she was writing.
::
One entry was deleted the night she disappeared.
::
The application had not yet checkpointed.
->
Recover the deleted entry.
Case Artifact
Elena Marchetti's Joplin data directory. Three files that
     matter:
database.sqlite
,
database.sqlite-wal
,
database.sqlite-shm
. The version is Joplin 2.14
     (Linux, prod build).
marchetti-2026-14-joplin.zip
(per-team artifact; do not share across teams — flags differ)
Submit Flag
TRANSMIT


## 📦 Files & Resources

| File / Resource | Source | Status | Local Path / URL |
| :--- | :--- | :--- | :--- |
| `marchetti-2026-14-joplin.zip` | `platform_attachment` | ✅ Downloaded | [marchetti-2026-14-joplin.zip](marchetti-2026-14-joplin.zip) |

## 🚩 Flag & Solution

- [ ] Solved

```
FLAG{...}
```

### Writeup / Notes

*(Write your solution steps and notes here)*
