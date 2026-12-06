# AE-no-S  ·  Ezpz

## Challenge

## Handout
```
handout/
├── challenge.py
└── output.txt
```

## Analysis
- Offline challenge — hand-rolled AES where SubBytes is replaced by the identity function (code comment: "AE-no-S replaces it with identity").
- `challenge.py`: modified AES implementation with identity SubBytes.
- `output.txt`: all-zero plaintext/ciphertext plus 128 basis pairs.

## Dead ends
