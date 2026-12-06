# You're lost? Use the map  ·  1 point  ·  Steganography

## Challenge
RingZer0 practice challenge — **Steganography**, worth **1** point · author **Mr.Un1k0d3r**. [Challenge page](https://ringzer0ctf.com/challenges/118) (login required).

> Download the file MD5 sum: a892385285c917f18f0f942457b90c0a

## Handout
```
handout/
└── a892385285c917f18f0f942457b90c0a.zip
```

## Analysis
- attempt-codex-01: ZIP contains a single JPEG map photo. Basic EXIF/binwalk/string checks did not reveal a separate payload; the intended trick appears to be zooming into the visible map labels. Candidate recorded in `meta.yml` as `FLAG-flaghsdf83ksk22` with low confidence because it is a visual read; the underlying visible label is `flaghsdf83ksk22`.

## Dead ends
- attempt-codex-01: empty-password steghide/outguess lanes were not available/useful in the sandbox, and metadata/carving produced no payload.
