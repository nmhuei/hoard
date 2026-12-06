# Beyond Reality Part 1  ·  3 points  ·  Web

## Challenge
RingZer0 practice challenge — **Web**, worth **3** points · author **NSEC 2019 (ldionmarcil)**. [Challenge page](https://ringzer0ctf.com/challenges/327) (login required).

> Go to this challenge

## Handout
```
handout/
└── index.php
```

## Analysis
- Attempt `attempt-codex-01` found the live challenge service at `http://challenges.ringzer0ctf.com:10327/`; the page only calls `/getimage.php?id=N&quality=75` for ids 1..5.
- The `getimage.php` behavior strongly suggests server-side image processing/ImageMagick, but initial source-disclosure, id traversal, command-substitution, backup-file, and image-metadata probes did not recover a flag.

## Dead ends
- Enumerating image ids 0..80 only returned ids 1..5; no hidden numeric image id was found.
- Downloaded JPEGs had only JFIF `Photo ID N` comments and no appended payloads via `binwalk`; quality variants did not reveal visual text.
- `quality` accepts numeric-ish parser edges but extra ImageMagick args and shell command-substitution probes did not produce a controllable side effect.
