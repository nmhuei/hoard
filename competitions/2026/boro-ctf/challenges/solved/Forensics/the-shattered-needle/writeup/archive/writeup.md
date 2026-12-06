# The Shattered Needle · Forensics · 100 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `boroCTF{gr3p_1s_y0ur_b3st_fr13nd_f0r_1nc1d3nt_r3sp0ns3}`

## Challenge

> Man I hate haystacks. Where is my needle!!!

Offline challenge. Handout: `the_haystack.zip` (~15.8 MB).

No network service; the entire challenge is finding a hidden flag inside a large file tree.

## Recon

Unzipping `the_haystack.zip` produces a three-level directory tree:

```
extract/
├── dir_1/         # 100 top-level directories
│   ├── sub_1/     # each has 100 subdirectories
│   │   ├── data_1.txt   # each has 10 data files
│   │   ├── data_2.txt
│   │   └── ...
│   └── ...
└── ...
```

Total: $100 \times 100 \times 10 = 100{,}000$ text files. The overwhelming majority contain one line:

```
System nominal. Sector clear.
```

Scattered among them — 5 files (one per fragment) — contain an anomaly line with a flag fragment:

```
Anomaly: [FLAG_FRAGMENT_N/5]: <fragment> End.
```

The 5 fragments are indexed 1/5 through 5/5 and concatenate to the full flag.

## Vulnerability / key insight

This is a pure **needle-in-a-haystack** forensics challenge. The "vulnerability" is the structure itself: the flag is split into 5 pieces and hidden at arbitrary paths inside $10^5$ files, with all other content being identical filler. The intended technique is recursive text search — `grep -r` (or equivalent) — which scans the entire tree in seconds, regardless of size.

General lesson: **when confronted with a large, flat file corpus and asked to find something, recursive grep is the tool**. It handles $10^5$ small text files effortlessly and is far faster than writing a custom script to open and read each file. The flag format anchor (`boroCTF{` or the structured anomaly marker `FLAG_FRAGMENT`) makes the grep pattern trivial to write.

Incident-response skills are the subtext: in a real IR scenario this mirrors grepping through log directories for an IOC string.

## Exploitation

### Step 1 — unzip the archive

```bash
cd solve/attempt-claude-01/
unzip ../../handout/the_haystack.zip -d extract/
```

This produces the 100,000-file tree under `extract/`.

### Step 2 — recursive grep for the flag fragments

Either anchor on the flag prefix:

```bash
grep -r "boroCTF" extract/
```

Or anchor on the structured marker:

```bash
grep -r "FLAG_FRAGMENT" extract/
```

Output (abridged, unsorted):

```
extract/dir_33/sub_65/data_8.txt:Anomaly: [FLAG_FRAGMENT_1/5]: boroCTF{gr3p_ End.
extract/dir_69/sub_89/data_10.txt:Anomaly: [FLAG_FRAGMENT_2/5]: 1s_y0ur_b3st_ End.
extract/dir_16/sub_17/data_1.txt:Anomaly: [FLAG_FRAGMENT_3/5]: fr13nd_f0r_ End.
extract/dir_56/sub_5/data_3.txt:Anomaly: [FLAG_FRAGMENT_4/5]: 1nc1d3nt_ End.
extract/dir_48/sub_53/data_2.txt:Anomaly: [FLAG_FRAGMENT_5/5]: r3sp0ns3} End.
```

### Step 3 — assemble the flag

Sort by fragment index and concatenate the bracketed parts (strip `boroCTF{` prefix duplication — only fragment 1 opens the brace):

| Fragment | Content |
|----------|---------|
| 1/5 | `boroCTF{gr3p_` |
| 2/5 | `1s_y0ur_b3st_` |
| 3/5 | `fr13nd_f0r_` |
| 4/5 | `1nc1d3nt_` |
| 5/5 | `r3sp0ns3}` |

Assembled: `boroCTF{gr3p_1s_y0ur_b3st_fr13nd_f0r_1nc1d3nt_r3sp0ns3}`

## Flag & lesson

```
boroCTF{gr3p_1s_y0ur_b3st_fr13nd_f0r_1nc1d3nt_r3sp0ns3}
```

The challenge collapses immediately on `grep -r`. No scripting required beyond the standard Unix toolbox. The deeper lesson: **scale alone is not security** — $10^5$ files with unique content in only 5 of them is no harder to search than 5 files, because `grep -r` is $O(n)$ in total bytes and modern SSDs handle it trivially. The challenge is a practical reminder that recursive grep is the incident responder's first-line search tool.
