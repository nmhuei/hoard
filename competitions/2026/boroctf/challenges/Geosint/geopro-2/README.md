# Geopro 2  ·  Geosint · 200 pts

## Challenge

What is the name of the nearest restaurant??? I'm hungry!

flag format: boroCTF{foreverflames_pizzeria}
(Replace any space with an underscore)

Remote: None (offline).

## Handout

- `geosint2.jpg` (92.3 KB)

## Analysis

**Stuck at comp close:** Geolocated to Andijan, Uzbekistan (almost certainly Bobur Avenue — distinctive covered-median BRT corridor + Stalinist frontage; "DORIXONA"=Uzbek pharmacy). No GPS in EXIF. Pinning the exact camera spot and reading the NEAREST restaurant off the map needed interactive Yandex/2GIS panorama navigation + a nearby-POI query — not doable headlessly, so it stalled at needs_browser with no verified restaurant name.
