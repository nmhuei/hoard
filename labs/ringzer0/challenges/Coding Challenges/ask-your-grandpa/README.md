# Ask your grandpa!  ·  2 points  ·  Coding Challenges

## Challenge
RingZer0 practice challenge — **Coding Challenges**, worth **2** points · author **Mr.Un1k0d3r's Dad**. [Challenge page](https://ringzer0ctf.com/challenges/172) (login required).

> Download the file MD5 sum: 8c80cb5cc7b85aee2ecc5c613af111c8

## Handout
```
handout/
└── 8c80cb5cc7b85aee2ecc5c613af111c8.zip
```

## Analysis
- attempt-codex-01 decoded the handout JPEG as an IBM 029/EBCDIC punched card. The card text reads `FLAG-DB-INDEX:3801,VAL:FLAG-B493801CDB-831ABDDFA628AC31`; the `VAL:` field is the candidate flag.

## Dead ends
- EXIF, strings, and binwalk on the extracted JPEG showed no useful metadata or appended payload; the solve path is the visible punched-card encoding.
