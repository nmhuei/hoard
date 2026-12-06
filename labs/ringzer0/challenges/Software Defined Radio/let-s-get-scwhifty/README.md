# Let's Get Scwhifty!  ·  5 points  ·  Software Defined Radio

## Challenge
RingZer0 practice challenge — **Software Defined Radio**, worth **5** points · author **Trustwave CTF 2020**. [Challenge page](https://ringzer0ctf.com/challenges/333) (login required).

> The aliens are on to us... They've started wearing tin foil hats and switched things up with their radio transmission. Can you crack their latest message? Download the file MD5 Sum: 1d3e3cfb8db99defb7be1aa1169bec2c

## Handout
```
handout/
└── 1d3e3cfb8db99defb7be1aa1169bec2c.zip
```

## Analysis
- Attempt `solve/attempt-codex-01`: public RadioNugget writeup confirms the missing ZIP should contain `sdr-challenge2.cfile`; intended solve is FSK demodulation in Universal Radio Hacker with `Samples/Symbol` around `200`, then ASCII view.

## Dead ends
- Attempt `solve/attempt-codex-01`: local `handout/` is absent; unauthenticated RingZer0 route variants for challenge `333` and MD5 `1d3e3cfb8db99defb7be1aa1169bec2c` return login/listing/not-authorized HTML, not the ZIP.
- Attempt `solve/attempt-codex-01`: public RadioNugget article screenshots redact the final flag text after `Flag-`; the visible waveform is too downsampled to reconstruct the full bitstream reliably.
- Attempt `solve/attempt-codex-01`: public profiles expose writeup IDs `12326`, `12721`, `12728` and filename `SDR-333-Let's Get Scwhifty.pdf`, but the actual documents are login-gated; Wayback/search/local artifact probes found no mirror.
