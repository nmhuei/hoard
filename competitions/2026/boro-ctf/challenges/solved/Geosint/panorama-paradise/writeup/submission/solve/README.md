Manual solve — see writeup.

The pipeline was executed inline (no saved script file):
1. PIL `_getexif()` → extract Panorama ID from EXIF tag 37510 (UserComment) for each of 10 JPEGs.
2. `curl` → Google `photometa/v1` API (no key) → parse lat/lng from JSON response.
3. Nominatim `/reverse?zoom=3` → country name per coordinate.

Artifacts from attempt-claude-02: `coords.json` (10 lat/lng pairs) and `countries.json` (10 country names).
