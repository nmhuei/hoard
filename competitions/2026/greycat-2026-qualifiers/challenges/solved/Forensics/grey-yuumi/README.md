# Grey Yuumi  ·  Forensics

## Challenge
> why u wanna capture my league gameplay? p.s. alt-tabbed out to draw some cats.

## Handout
```
handout/
└── grey_yuumi.tar.gz
```

## Analysis
- Offline challenge; `grey_yuumi.tar.gz` (18 MB) extracts to `grey_yuumi.pcapng` (84 MB USBPcap mouse capture) + `grey_yuumi.rofl` (12 MB LoL replay).
- "Grey Yuumi" = Yuumi the cat champion; "alt-tabbed out to draw some cats" is misdirection. Flag is NOT in the mouse USB drawing (genuine cat doodles). Flag is embedded in the champion (Yuumi) movement path inside the `.rofl` file, plotted per chunk.
- `.rofl` format: newer layout — header "RIOT"+0x0002+version string, ~81 zstd frames at offset 46; decompressed content is encrypted League netcode. Small chunks are plaintext as-is; big chunks/keyframes XOR ^0x1d.
- Accumulating champion positions across the whole game produces noise; flag only emerges when plotted per chunk (~60 s each).

## Dead ends
- Mouse USB path (dx/dy cumsum): 10 alt-tab gaps yield recognizable bird/cat/animal doodles — genuine decoys, not flag text. Spent heavy effort on edge-clamping, per-gap ASCII rendering, pen-down isolation; none produced flag text.
- `.rofl` standard header parse fails (custom/newer layout): header "RIOT"+0x0002+version string, ~81 zstd frames at offset 46; decompressed content is encrypted League netcode. Early attempts at chunk-level XOR/decryption produced noise because saved `frames/*.bin` were double-XOR'd — clean source is `plain/pXX.bin` (small chunks plaintext as-is, big chunks/keyframes ^0x1d).
- Accumulating champion positions across the whole game into one plot produces noise; flag only emerges when plotted per chunk (~60 s each).
