# Panorama Paradise — Geosint — 300 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{Argentina,Egypt,India,Australia,Myanmar,Ecuador,Iceland,Kyrgyzstan,Ghana,Russia}`

## 1. Solve script

Manual scripted solve — see `solve/README.md`. No standalone script file; the pipeline was executed inline by the agent via Bash calls.

## 2. TL;DR — vuln + how to solve (≤100 words)

The 10 JPEGs were saved by "Street View Download 360", which embeds a Google Street View Panorama ID in EXIF `UserComment`. Each ID was extracted with PIL, then resolved to exact GPS coordinates via Google's unauthenticated `photometa/v1` API (street panos use type `!1e2`; photospheres `!1e10`). Coordinates were reverse-geocoded to country names with Nominatim at zoom level 3. All 10 countries were identified without any visual analysis.

## 3. Model used + how long it took

Model: Claude Opus 4.8 (1M context). Two independent attempts, each ~10–15 min. Total: ~25 min.

## 4. Steering / particular prompts (chain of thought)

Primary steer: "Check EXIF before doing any visual analysis." The EXIF `Software` tag ("Street View Download 360") immediately signalled the Panorama ID approach. Follow-up: distinguish street panos from photospheres (IDs starting `CIHM0og`/`CIABIh`) to use the correct API type tag. Both attempts were independent re-verifications that agreed exactly, confirming the flag before submission.
