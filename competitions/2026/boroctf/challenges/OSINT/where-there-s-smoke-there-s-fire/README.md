# Where there's smoke, there's fire.  ·  OSINT · 200 pts

## Challenge

My dad told me a story about how around the time of Halo 3's release, when he was driving home, he saw a massive plume of smoke in the distance while he was coming off of Butterfly Court onto Turtle Creek. What's even crazier is that that a Google Maps car was right behind him. I wonder if it ever got onto the maps? To this day, he's wondered if it was captured on camera. Do you know the former name of the street where the fire occured?

Flag Format: boroCTF{Street_Suffix}

Remote: None (offline).

## Handout

None (no handout files — remote/description-only).

## Analysis

Location identified with high confidence: the viral 2008 Google Street View "house on fire" = Eagle Point Drive, Gibson/Sherwood, Arkansas 72120 (~34.8853, -92.2390); fire engines staged on Butterfly Drive, burning house ~12 Eagle Point Dr. OSM Overpass confirms the real subdivision streets (Turtle Creek, Butterfly, Eagle Point). The flag = the former name (suffix) of that street.

**Stuck at comp close:** the former street name is not in any text source — OSM way history (v1–v8) only ever shows "Eagle Point Dr", OpenHistoricalMap is empty, no plat/news/realestate rename found, and the Street View metadata endpoints need a browser session/API key (HTTP 400 from host). The intended path is Google Maps Street View historical imagery (time-slider to the 2007/2008 fire capture, read the old street sign/label); no browser run was made, so the former-name suffix was never read. No flag fabricated.
