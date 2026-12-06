# It's So Easy  ·  OSINT · 200 pts

## Challenge

I met this guy at a concert a while back, and he was SO COOL!

I wish I could have gotten his contact info, but you know it's been YEARS! There's no way I find him again, right?!

One of my core memories was of him taking a photo of the singer playing piano during one of my favorite songs during November Rain! He did mention he wanted to start a social media account some time.

If you could find him, I'd really appreciate it!!

Find the venue city and date of the concert.

THREE ATTEMPTS ONLY.

Flag format: boroCTF{VenueCity_mm_dd_yyyy}

Remote: None (offline).

## Handout

- `image0.jpg` (705.5 KB)

## Analysis

Subject IDed: Slash / Guns N' Roses, November Rain waterfall LED backdrop → 2022–2023 "We're F'N' Back!" tour (30+ candidate cities). EXIF has no GPS/date, no venue text in-frame.

**Stuck at comp close:** the decisive step is a reverse-image-search of `image0.jpg` to find the fan photographer's new social account (caption + post date + tagged location) — headless tools can't reverse-image-search, no browser run was made, so venue city + date were never pinned. Visuals alone don't disambiguate the city, and the "three attempts only" cap meant no guessing.
