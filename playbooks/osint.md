# osint — playbook (open-source intelligence)

> PUBLIC sources only — no intrusion, no logins, no contacting real people (HARD RULE #1). NEVER
> fabricate; cite every source URL. Self-verify via MCP `verify_flag` when locally checkable, else hand
> the cited fact to the operator. Full OSINT toolchain NOT yet installed (ISSUES #2) — `maigret`/
> `exiftool` + WebSearch/WebFetch are the workhorses; install specialised tools on demand.

## Toolchain
- **username/person:** `maigret` (in the image), `sherlock` (on demand), WebSearch across platforms.
- **image:** `exiftool` (GPS/EXIF), reverse-image search (Google/Yandex/Bing), visual geolocation cues.
- **metadata:** `exiftool` (images/PDF/Office), `pdfinfo`, embedded thumbnails (`exiftool -b -ThumbnailImage`).
- **domain/infra:** `whois`, certificate-transparency (crt.sh), passive DNS, `web.archive.org` snapshots.

## Method by shape
- **Find a person/handle:** pivot the username across platforms (`maigret <user>`); cross-reference bio/avatar/posts; follow links to the asked fact (real name, email, location).
- **Geolocate an image:** read EXIF GPS first (`exiftool`); if stripped, reverse-image-search + geolocate from signage/architecture/license-plate region/sun angle/vegetation → place → coordinates.
- **Metadata leak:** `exiftool` author/software/timestamps; PDF/Office revision history; cropped-image recovery (Acropalypse-style) if a screenshot was cropped.
- **Domain/IP history:** WHOIS + crt.sh for subdomains; `web.archive.org` for a page's past content (the flag is often in an old snapshot).

## Key technique
The answer is a **real-world fact** — pivot from the one given datum (handle/image/domain) outward and
**corroborate against ≥2 independent public sources** before reporting. A single source can be a plant;
two agreeing sources is the bar. Cite exact URLs; partials stay partials.
