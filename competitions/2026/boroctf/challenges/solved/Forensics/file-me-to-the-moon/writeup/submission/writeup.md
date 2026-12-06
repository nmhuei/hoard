# File Me to the Moon — Forensics — 100 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{pptx}`

## 1. Solve script

Manual solve — no script required. See `solve/README.md`.

## 2. TL;DR — vuln + how to solve (≤100 words)

`file superfile` returned "Microsoft PowerPoint 2007+". The file is a ZIP (magic `PK\x03\x04`) — an OOXML package. Unzipping and reading `[Content_Types].xml` confirmed the main part's MIME type as `application/vnd.openxmlformats-officedocument.presentationml.presentation.main+xml`, i.e. a standard `.pptx` (not a template `.potx` or show `.ppsx`). `docProps/app.xml` corroborated `<Application>Microsoft Office PowerPoint</Application>`. Extension = `pptx`.

## 3. Model used + how long it took

Model: claude-opus-4-8 (1M context). Time: ~2 min.

## 4. Steering / particular prompts (chain of thought)

`file` first to get the broad type, then unzip to read `[Content_Types].xml` for the exact OOXML MIME type that disambiguates `.pptx` vs `.potx` vs `.ppsx`.
