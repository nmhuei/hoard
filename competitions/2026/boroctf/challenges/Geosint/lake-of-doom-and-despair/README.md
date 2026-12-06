# Lake of Doom and Despair  ·  Geosint · 200 pts

## Challenge

What a beautiful lake. I wish I had fins. I want swim now. Find lake name

flag format: boroCTF{lake_name}

Remote: None (offline).

## Handout

- `LakeOfDoom.jpg` (218.6 KB)
- `LakePic2.png` (2.8 MB)

## Analysis

**Stuck at comp close:** Both images are unmodified Google Street View exports with no GPS/EXIF/XMP and no stego/appended data; the zoomed car plate was too motion-blurred to read. Visual read narrows to Nordic boreal taiga (Finland/Sweden — birch+spruce, Falun-red barn, gravel road); the title implies a translated Finnish/Swedish "doom/despair" lake name (e.g. Helvetinjarvi), but no candidate was matched to the photos. Required reverse-image + Street View matching to coordinates — not doable headlessly, so it stalled at needs_browser with no verified flag.
