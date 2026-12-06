# Shiny  ·  OSINT · 300 pts

## Challenge

� 140 is NOTHING. oh wait. those aren't hours... Doesn't count that's impossible!

We need to go big or go home! These times are too little

Find the date of mdhdlimv2

Format: boroCTF{6/12/2026}

Format: boroCTF{month/day/year}

Remote: None (offline).

## Handout

None (no handout files — remote/description-only).

## Analysis

Channel confirmed: the leading 💎 + "hours/impossible times" + "mdhd" (MP4 media-header duration atom) → YouTube @shinywr (UC747kxnP5gZY2pvy3FsDkFw), whose 💎 video = "1,234,567 hours 30 min" (~140 years), uploaded 2026-01-05. Full shinywr video/date facts pulled (Wikitubia + RSS). mdhd creation_time on the YouTube-served files = 0 (1904 epoch, re-encoded by Google) → file-date theory dead.

**Stuck at comp close:** 8/10 submission attempts used, ALL incorrect (upload dates, premiere date, several billion-hour figures read as Unix/1904-epoch timestamps). The token "mdhdlimv2" never decoded (Caesar/Atbash/Affine/Vigenère/keyboard/base-N) to any word/handle/video-id, so which specific shinywr video/date it pins was never determined — remaining candidates are low-confidence and the 2 final tries were held back pending a real steer. (Anomaly: 5–8 wrong submissions were made on a `human-only`-style challenge, burning most of the 10-try budget.)
