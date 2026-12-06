# A ghost sound  ·  2 points  ·  Steganography

## Challenge
RingZer0 practice challenge — **Steganography**, worth **2** points · author **Cedrick Chaput**. [Challenge page](https://ringzer0ctf.com/challenges/22) (login required).

> Can you find what they are saying? Download the file MD5 sum: 2ab1a5fef5bb723ac5cde7724270de50

## Handout
```
handout/
└── 2ab1a5fef5bb723ac5cde7724270de50.zip
```

## Analysis
- `attempt-codex-01`: the zip contains a 4.99s stereo 22050 Hz PCM WAV. The stereo channels are identical; the flag is visible directly in a low-frequency spectrogram. Candidate queued for human submission: `FLAG-H2Bia18`.

## Dead ends
- `attempt-codex-01`: L/R difference and simple LSB text extraction did not produce hidden text; the useful lane was spectrogram rendering.
