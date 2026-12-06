---
model: claude-opus-4-8[1m]
approach: image inspection + EXIF + text OSINT; needs reverse-image-search (browser)
outcome: needs_browser — scene = Darvaza Door to Hell, Turkmenistan; man not named via text search
---

## Notes
Task: name (full, incl middle initial) of the man in handout/fireman.jpg; operator builds boroCTF{first_m_last} lowercase, spaces->underscores. Example boroCTF{forever_f_flames}. Remote: none.

Image: JPEG 107x121, 6.5KB, NO EXIF (exiftool empty), strings = only JFIF/scan data.

Visual: man standing, thumbs-up, blue/white plaid shirt, dark cap+glasses; an EMPTY manual wheelchair beside him; behind = burning crater + low metal fence = the Darvaza gas crater ("Door to Hell"), Turkmenistan. Matches fireman/flames theme.

Needs browser: man can't be named from scene alone — classic reverse-image-search OSINT. Text WebSearch (multiple queries) does NOT converge; only generic Darvaza articles + unrelated wheelchair travelers (Renee Bruns = female full-time wheelchair user, doesn't match standing man + empty chair). No image-upload/Lens/Yandex/TinEye in this harness.

Operator steps: 1) reverse-image-search the jpg (upscale) on Yandex Images first, then Google Lens, then TinEye. 2) open source page (likely travel blog about Darvaza or a disability/"every country" feature) — name w/ middle initial in caption. 3) verify name tied to THIS photo, don't guess. 4) flag = boroCTF{first_middleinitial_last} all lowercase.

Dead ends: EXIF empty; strings nothing; text-only search no named hit.
