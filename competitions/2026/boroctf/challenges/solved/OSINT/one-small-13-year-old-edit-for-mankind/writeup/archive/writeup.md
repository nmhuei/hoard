# One Small (13 Year Old Edit) for Mankind · OSINT · 200 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `boroCTF{Ericl_December_17_2013}`

## Challenge

> "So, here we are and here I am. Exactly what I'm going to do here is a mystery, although editing wikipedia is addicting." - my friend, a genius predictor
>
> - Baltimore, Maryland
> - Pomona, California
> - Grand Rapids, Michigan
> - London, Ontario, Canada
>
> Find the username of the author and the date of the edit.
>
> Format: `boroCTF{SolarityPy_April_20_1967}`

Remote: None (offline / open-source intelligence only).

## Recon

Three data elements are embedded in the challenge:

1. **A verbatim quote** — taken from a Wikipedia user page, attributed to "my friend, a genius predictor."
2. **Four cities** — appear to be a coded list, not a location puzzle on their own.
3. **The title** — "One Small (13 Year Old Edit) for Mankind" is a wordplay on the Apollo 11 moon-landing quote, hinting at: a NASA moon mission, and an edit that is ~13 years old relative to the competition date (2026 − 13 ≈ 2013).

## Vulnerability / Key Insight

This is a **Wikipedia revision-history OSINT** challenge. The intended workflow is:

1. Identify a Wikipedia user via their verbatim userpage quote.
2. Recognise that the four cities are the hometowns of the **Artemis II** crew (announced April 2023).
3. Realise the "genius predictor" framing means this user created (or significantly edited) the Artemis II article *years before* the crew was announced.
4. Pull the earliest revision of the Artemis II Wikipedia article and read off the username + date.

**General technique:** Wikipedia stores a complete, public revision history for every article and every user page, accessible both through the web interface (History tab) and the MediaWiki API (`action=query&prop=revisions&rvdir=newer`). Pulling the `rvlimit=1` oldest revision of a page reveals the original creator, timestamp, and edit summary. This pattern — quote → user → article they created/edited years early → flag — is a well-established OSINT chain on public edit histories.

## Exploitation

### Step 1 — Find the Wikipedia user from the quote

Search Wikipedia's User namespace for the exact quote:

```
https://en.wikipedia.org/w/index.php?search=%22editing+wikipedia+is+addicting%22&ns2=1
```

The top result is **User:Ericl**, whose userpage reads (verbatim):

> "So, here we are and here I am. Exactly what I'm going to do here is a mystery, although editing wikipedia is addicting."

Username confirmed: **Ericl**.

### Step 2 — Decode the four cities as the Artemis II crew

The four cities map directly to the four Artemis II crew members:

| City | Crew member | Role |
|---|---|---|
| Baltimore, Maryland | Reid Wiseman | Commander (NASA) |
| Pomona, California | Victor Glover | Pilot (NASA) |
| Grand Rapids, Michigan | Christina Koch | Mission Specialist (NASA) |
| London, Ontario, Canada | Jeremy Hansen | Mission Specialist (CSA) |

This crew was announced in April 2023. The challenge title nods to a *moon mission* (Apollo echo) and a 13-year-old edit, pointing to the Artemis II Wikipedia article having been created around 2013.

### Step 3 — Find the earliest revision of the Artemis II article

Query the MediaWiki API for the first revision of the "Artemis II" article (originally titled "Exploration Mission 2"):

```
https://en.wikipedia.org/w/api.php?action=query&prop=revisions&titles=Artemis%20II&rvlimit=2&rvprop=timestamp|user|comment&rvdir=newer&format=json
```

Response (relevant fields):

```json
{
  "revisions": [
    {
      "user": "Ericl",
      "timestamp": "2013-12-17T15:50:31Z",
      "comment": "Created page with \"'''Exploration Mission 2''' is scheduled to be the first manned mission of NASA's Orion...\""
    },
    {
      "user": "Ericl",
      "timestamp": "2013-12-17T15:51:47Z",
      "comment": "(follow-up edit)"
    }
  ]
}
```

**Ericl** created the Artemis II article on **December 17, 2013** — roughly 10 years before the crew was publicly announced, making them the "genius predictor."

### Step 4 — Construct the flag

Format given: `boroCTF{username_Month_Day_Year}`

- Username: `Ericl`
- Month: `December`
- Day: `17`
- Year: `2013`

```
boroCTF{Ericl_December_17_2013}
```

## Flag & Lesson

```
boroCTF{Ericl_December_17_2013}
```

**Why it worked:** Wikipedia's public revision history is fully searchable and queryable via the MediaWiki API. A verbatim quote from a user page pinpoints an account; crew hometowns decode to a specific NASA mission; the title's "13 year old edit" pin-points the creation year. The flag encodes the creator's username and the creation date of the article.

**Lesson:** For Wikipedia OSINT chains — (1) full-text-search User namespace for verbatim quotes to find accounts; (2) use `rvdir=newer&rvlimit=1` on the API to pull the creation revision of any article; (3) cross-reference indirect clues (crew hometowns, mission names) to identify which article to target. This pattern recurs in OSINT competitions.
