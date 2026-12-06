# Geopro 4 — Geosint — 100 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{rizal_street}`

## 1. Solve script

Manual solve — no script. See `solve/README.md`.

## 2. TL;DR — vuln + how to solve (≤100 words)

`street.png` is a Google Street View screenshot with a Maps pin on a restaurant labelled "Pizza Junction" and a blue building labelled "MEDICUS". Vehicle types (tricycles, jeepney) indicate Philippines. Searching "Pizza Junction Philippines" on Tripadvisor resolves to Rizal Street, Roxas City, Capiz. Medicus independently lists the same street — two-source confirmation. Flag formatted as `boroCTF{rizal_street}`.

## 3. Model used + how long it took

Model: Claude Opus 4.8 (1M context). Time: ~5 min.

## 4. Steering / particular prompts

Extract every readable text label from the image, pivot on the most unique business name first (Pizza Junction), then cross-check with a second landmark (Medicus). Search local directories / Tripadvisor for the street address.
