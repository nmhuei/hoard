# Solarologist  ·  OSINT · 200 pts

## Challenge

Description: It was so many years ago now. I remember it was June 17th, 2005. 
I was doing my research on the culmination, which struck at exactly 13:24:37 UTC+1 during the long 17-hour, 17-minute, and 20-second daylight. 
I want to go back to that place. I heard that something was built there right on the water, bringing potection to the bridges around it. What is a landmark I can remember it by?

example: boroCTF{tokyo_tower}

Remote: None (offline).

## Handout

None (no handout files — remote/description-only).

## Analysis

Solar-geometry geolocation:
- **Longitude** from the transit time. Sun culminates at 13:24:37 UTC+1 = 12:24:37 UTC on 2005-06-17; solving for the meridian where transit occurs at that UTC gives **lon ≈ 5.926 W** (reproduces the second exactly).
- **Latitude** from daylight length. 17h17m20s of daylight near the June solstice fixes **lat ≈ 54.6–54.7 N** (mild sensitivity to the refraction/horizon model).
- => **Belfast, Northern Ireland** (54.597 N, 5.930 W).

Riddle "built right on the water, bringing protection to the bridges around it"
=> **Lagan Weir** — barrage/flood barrier across the River Lagan (completed 1994),
sited between the Queen Elizabeth Bridge and the M3 cross-harbour bridge; controls
river level to prevent flooding and preserve air-draft under the city's bridges.
Candidate flag: `boroCTF{lagan_weir}` (verification: astronomy reproduced with ephem;
landmark is an OSINT deduction, no programmatic flag check possible — offline).
