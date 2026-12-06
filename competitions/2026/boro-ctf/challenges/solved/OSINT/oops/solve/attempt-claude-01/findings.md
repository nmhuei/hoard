---
model: claude-opus-4-8[1m]
approach: OSINT trivia — match description to 2024 CrowdStrike incident, web-confirm file name
outcome: candidate flag boroCTF{channel_file_291}; trivia, no remote to self-verify (format-derived)
---

## Notes

Clue: friend ~2 years ago (challenge 2026 -> ~2024) pushed a file change that "disrupted millions of systems at unprecedented scale" = CrowdStrike outage 19 Jul 2024 (~8.5M Windows BSODs). Faulty config = Channel File 291 (C-00000291*.sys), per CrowdStrike RCA.

Flag format boroCTF{file_name_67} = lowercase words + trailing number -> channel_file_291.
Candidate: boroCTF{channel_file_291}

Alternates if rejected: boroCTF{Channel_File_291}.
Sources: crowdstrike.com/en-us/blog/channel-file-291-rca-available/, thehackernews.com/2024/08/crowdstrike-reveals-root-cause-of.html
