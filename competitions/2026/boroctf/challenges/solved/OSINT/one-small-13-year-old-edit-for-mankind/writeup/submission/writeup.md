# One Small (13 Year Old Edit) for Mankind — OSINT — 200 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{Ericl_December_17_2013}`

## 1. Solve script

Manual solve — no script. See `solve/README.md` and the detailed archive writeup.

## 2. TL;DR — vuln + how to solve (≤100 words)

The challenge quote is verbatim from Wikipedia **User:Ericl**'s user page. The four cities are hometowns of the Artemis II crew (Wiseman, Glover, Koch, Hansen). The title hints at a ~13-year-old edit predicting a moon mission. Querying the MediaWiki API (`rvdir=newer&rvlimit=1`) on the Artemis II article shows Ericl created it on 2013-12-17 — years before the crew announcement. Flag assembled from username + creation date.

## 3. Model used + how long it took

Model: Claude Sonnet 4.6 (claude-sonnet-4-6). Time: ~15 min (1 attempt).

## 4. Steering / particular prompts (chain of thought)

Searched Wikipedia User namespace for the verbatim quote → User:Ericl. Decoded the four cities as crew hometowns → Artemis II. Pulled earliest revision via MediaWiki API (`rvdir=newer`) to confirm Ericl as creator and extract the 2013-12-17 timestamp.
