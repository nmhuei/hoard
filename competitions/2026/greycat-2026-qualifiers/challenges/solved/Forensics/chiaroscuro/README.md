# Chiaroscuro  ·  Forensics

## Challenge
> I recently went to art school to brush up my skills before I apply to join the world-renowned greyhats publicity team. I picked up an unusual technique there: painting onto sound. I tried it on this piano piece. To the untrained ear, nothing is amiss.

## Handout
```
handout/
└── painted_audio.wav
```

## Analysis
- Offline challenge; no remote service. Author: Hexerberg.
- `painted_audio.wav` — RIFF WAVE, 16-bit PCM, stereo, 48 kHz, ~1.4 MB (piano recording with hidden flag).

## Dead ends
- Spectrogram image steganography (classic "painted into spectrogram" reading) — no visible flag in L/R/mid/side STFT grids.
- Note-domain / CQT / BWV 846 comparison (bwv_grid_probe.py) — chroma similarity ~0.58, no structured decode.
- RIFF chunk forensics, binwalk/foremost/exiftool/steghide — no embedded container.
- AudioPaint RGB mapping, L−R offset recombine, symbolic note layer — all dry.
- Detuning / pitch shift analysis — no signal.
- Debussy Rêverie MIDI alignment — chroma mismatch, no flag.
