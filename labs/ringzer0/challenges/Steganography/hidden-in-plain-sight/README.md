# Hidden In Plain Sight  ·  2 points  ·  Steganography

## Challenge
RingZer0 practice challenge — **Steganography**, worth **2** points · author **NSEC 2015**. [Challenge page](https://ringzer0ctf.com/challenges/188) (login required).

> Download the file MD5 sum: 7607cb574e040fec38cec54ac37b40e8

## Handout
```
handout/
└── 7607cb574e040fec38cec54ac37b40e8.zip
```

## Analysis
- Codex attempt 01: the ZIP contains one ASCII text file that is a hex-dump rendering of Phrack issue 7 phile 3, "Hacker's Manifesto". Parsing the left hex-byte columns reconstructs the article text.
- Diffing the reconstructed article against the canonical Phrack page reveals the modified/inserted characters in order: `FLAG-NothingIsEverWhatItSeems`. Repro script: `solve/attempt-codex-01/solve.py`.
- Nonce-gated reproduction via `solve/attempt-codex-01/run_verify.py` saved `verify_flag_result.json` with `reproduced=true`, `flag_in_output=true`, and `nonce_roundtripped=true`; low confidence is only the generic verifier's stale non-RingZer0 format warning.

## Dead ends
- Extracting only isolated uppercase letters inside lowercase words gives partial `LAGAS`; the full message requires a canonical text diff, because several hidden characters are inserted punctuation/lowercase/substitutions rather than embedded capitals.
