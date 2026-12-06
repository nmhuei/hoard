# Oops... · OSINT · 100 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `boroCTF{channel_file_291}`

## Challenge

> My friend (again) was telling me a story about how around two years ago, he may or may not have
> accidentally pushed a change to a file that disrupted millions of systems at an unprecedented scale.
>
> What was the general name of the configuration file that he modified that broke everything?
>
> Flag Format: `boroCTF{file_name_67}`

No handout. Remote: none. Description-only.

## Recon

The challenge provides only the description — no files, no service. The key signals are:

- "around two years ago" — the competition ran June 2026, so "~2 years ago" points to mid-2024.
- "pushed a change to a file" — a software/configuration update.
- "disrupted millions of systems at an unprecedented scale" — a global IT outage.

These clues unambiguously identify the **CrowdStrike Falcon sensor outage of 19 July 2024**, in which a faulty content-configuration update caused approximately 8.5 million Windows machines to BSOD simultaneously — at the time the largest single IT outage on record.

## Vulnerability / key insight

**This is a current-events OSINT trivia question.** The technique is recognising a well-known public incident from its descriptors and then mapping the incident to a specific artefact name.

The CrowdStrike outage was caused by a defective **Channel File** update. Channel Files are content-configuration files (`.sys` extension, but not drivers) used by the Falcon sensor's Rapid Response Content system to define behavioural detection patterns. The specific file responsible was **Channel File 291** (internally `C-00000291*.sys`), which contained a malformed Template Instance that triggered an out-of-bounds memory read in the sensor's Content Interpreter — causing an unhandled exception and a kernel crash (BSOD) on every affected Windows host.

CrowdStrike published a Root Cause Analysis (RCA) naming the file explicitly:
- `https://www.crowdstrike.com/en-us/blog/channel-file-291-rca-available/`
- Corroborated by: `https://thehackernews.com/2024/08/crowdstrike-reveals-root-cause-of.html`

## Exploitation (flag derivation)

The flag format template `boroCTF{file_name_67}` shows the convention: lowercase words joined by underscores, trailing number is part of the name itself.

Applying that to "Channel File 291":
- `channel_file_291`

Candidate flag: `boroCTF{channel_file_291}`

No script needed — this is a lookup/recall exercise. Verified by submission to the platform (accepted).

## Flag & lesson

```
boroCTF{channel_file_291}
```

**Why it worked:** The description's scale ("millions of systems", "unprecedented") combined with the timeframe (~2024) maps uniquely to the CrowdStrike Falcon Channel File 291 incident. Once the incident is identified, the specific artefact name is in CrowdStrike's own public RCA.

**General technique for OSINT trivia:** parse the temporal and scale signals first (when + how big), cross-reference against known major incidents in that window, then look up the precise technical artefact name from authoritative sources (vendor post-mortems, CVEs, official RCAs). Don't guess — go to the primary source (CrowdStrike's own blog) to get the exact name and avoid casing/spelling variants.
