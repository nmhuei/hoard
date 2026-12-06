# Am I Obsessed?  ·  OSINT · 100 pts

## Challenge

There's this actor in a movie I just watched who is so cool. But I can't happen to remember her name...

So I did what any sane person would do,  and I sketched her out and pinned the sketch to my bedroom wall!

I mean, just because you chose this for her, doesn't make it less real, right?

Please find her name... or I'll go crazy.

(Only 4 Attempts)

> Flag format: boroCTF{firstname_lastname}

Remote: None (offline).

## Handout

- `roughsketch.png` (85.8 KB)

## Analysis

PNG is clean (only IHDR/IDAT/IEND, no tEXt/EXIF/trailing data); faint marks confirmed to be lace embroidery + coffee stains, not hidden text — so it reduces to pure visual reverse-image OSINT on a hand-drawn pencil sketch of an actress (real name → `boroCTF{firstname_lastname}`). **Stuck at comp close:** identifying the actress needs face/reverse-image search (PimEyes/Yandex/Lens), impossible with Read+curl; the 4-attempt cap also forbade guessing.
