# Geopro 3  ·  Geosint · 200 pts

## Challenge

What is the really tall building I'm looking at...

flag format: boroCTF{building_name}
(Replace any space with an underscore)

Remote: None (offline).

## Handout

- `geosint3.jpg` (121.1 KB)

## Analysis

**Stuck at comp close:** Geolocated with high confidence to Edmonton ICE District (JW Marriott sign, corten panels, twin skybridges). EXIF stripped, no GPS. An earlier UNVERIFIED candidate `boroCTF{Stantec_Tower}` was rejected on submission. Could not disambiguate the exact "really tall building" offline among the remaining towers (Edmonton Tower / JW Marriott-Legends / Stantec) — needed reverse-image/Street View matching, so it stalled at needs_browser with no verified flag.
