---
model: claude-opus-4-8[1m]
approach: OSINT — identify the viral 2008 Google Street View house fire, locate it, find the street's former name
outcome: needs_browser — location fully identified (Eagle Point Drive, Gibson/Sherwood AR), former name needs Google Maps Street View historical imagery
---

## Notes

Challenge: Halo 3 release (Sep 2007), smoke plume seen coming off Butterfly Court onto Turtle Creek,
Google Maps car behind. Asks former name of the street where the fire occurred. Flag boroCTF{Street_Suffix}.

IDENTIFICATION (high confidence): the famous viral 2008 Google Street View "house on fire".
- Eagle Point Drive, Gibson/Sherwood, Arkansas 72120 (Pulaski County); burning house ~12 Eagle Point Dr.
- Fire engines staged on Butterfly Drive; burning house on Eagle Point Drive.
- OSM Overpass confirms real subdivision streets: Turtle Creek Drive/Court, Butterfly Drive/Court,
  Eagle Point Drive, Antler Way Drive/Court. Eagle Point Dr ~34.8853,-92.2390 (way 73033239).
Sources: ritholtz.com, neatorama.com, gawkerarchives.com, googlesightseeing.com, gizmodo.com.

BLOCKED: former name of Eagle Point Drive not in text sources.
- OSM way history v1-v8 (2010-2020): only ever "Eagle Point Dr/Drive"; no old_name/alt_name/TIGER hist.
- OpenHistoricalMap empty. No plat/news/realestate rename. Google SV metadata API needs key;
  internal photometa/GeoPhotoService endpoints HTTP 400 from host (need browser session).

Intended path = Google Maps Street View HISTORICAL imagery: go to fire scene on Eagle Point Drive,
time-slider to oldest capture (2007/2008, still shows fire+trucks), read the FORMER street name
(street sign in-image or older Google label). Flag = boroCTF{<former name suffix>}.

Operator browser steps:
1. Google Maps -> "Eagle Point Drive, Sherwood AR 72120" (34.8853,-92.2390).
2. Street View near Butterfly Dr–Eagle Point intersection / cul-de-sac.
3. Clock / "See more dates" -> earliest capture showing smoke + fire engines.
4. Read street sign / label = former street name; also read any visible sign text in the fire pano.
5. boroCTF{<that former name's suffix>}.

Anti-fabrication: did NOT guess a flag. Answer is a single street-suffix word read from historical SV.
