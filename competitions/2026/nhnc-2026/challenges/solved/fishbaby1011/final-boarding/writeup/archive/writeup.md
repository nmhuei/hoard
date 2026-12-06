# Final Boarding — Archive Writeup

- **Category:** fishbaby1011 (OSINT)  ·  **Points:** 500  ·  **Flag:** `NHNC{20260505_GK55}`
- **Format required:** `NHNC{YYYYMMDD_FLIGHT}` (IATA flight number, e.g. `BR198` — not the ICAO callsign)

## Challenge
A single handout photo (`Final_boarding.png`) of an aircraft taken at a boarding gate. Story: the last day of the author's trip, end of **Golden Week** in Japan, photographing the aircraft of the flight they were about to board. Recover **(1)** the date the photo was taken and **(2)** the IATA flight number.

## Solution

### Half 1 — the date (`20260505`), from EXIF
The PNG carries an intact camera EXIF block (Google **Pixel 8**, `HDR+`):

```
DateTimeOriginal = 2026:05:05 14:49:53
OffsetTimeOriginal = +09:00        # JST — consistent with Japan
```

So the photo was taken **2026-05-05** (Japan time) — the last day of Golden Week 2026, matching the prompt. → `YYYYMMDD = 20260505`.

(There is **no** GPS lat/long in the EXIF — only `GPSImgDirection = 134° (magnetic)` — so the airport is identified from the image, not a geotag.)

### Half 2 — the flight (`GK55`), from the aircraft + a flight tracker
The aircraft in the photo is a **Jetstar Japan** jet (IATA carrier code **`GK`**). Cross-referencing the aircraft/airport against a flight-history tracker (FlightRadar24 / FlightAware) for that carrier at that airport on **2026-05-05** identifies the specific service the author boarded: **flight `GK55`** (IATA number, as required — not the ICAO callsign).

## Flag
```
NHNC{20260505_GK55}
```

## Notes
Solved by the operator. EXIF gives the date deterministically; the flight number is the plane-spotting + flight-tracker OSINT half. No solve script (manual OSINT).
