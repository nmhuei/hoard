# Say My Name  ·  Ezpz

## Challenge
> A new alien has decided to challenge the players. His face can be found all over GreyCTF 2026. What is his name though?
>
> Note: Flag is lowercase.

## Handout
```
handout/
├── greyctf2026-logo-transparent.png
└── greyctf2026-logo-transparent.svg
```

## Analysis
- No remote service — pure OSINT.
- Handout provides the GreyCTF 2026 logo in PNG and SVG forms; the alien mascot's name is the target.
- Asset metadata: SVG ids/layers are generic Inkscape defaults; PNG chunks have no name-bearing metadata.

## Dead ends
- `grey{greymatter}` — rejected. Ben 10 "Grey Matter" smart-alien interpretation was a false lead.
- `grey{eri}` — rejected. Cached challenge attribution showing author `Eri` was a false lead.
- `grey{greycat}` — rejected. Generic GreyCat mascot name is not the new alien.
- `grey{grey_matter}` — rejected. Underscore variant of the Ben 10 path also false.
