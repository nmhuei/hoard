# Attention Dinosaure Survive  ·  2 points  ·  Forensics

## Challenge
RingZer0 practice challenge — **Forensics**, worth **2** points · author **PRL**. [Challenge page](https://ringzer0ctf.com/challenges/92) (login required).

> Download the file MD5 sum: c7afb12d982f3683cc3b27233869157d

## Handout
```
handout/
└── c7afb12d982f3683cc3b27233869157d.zip
```

## Analysis
- Codex attempt 01: ZIP contains an EnCase/EWF image. Exporting it to raw reveals an NTFS volume with two alternate data streams named `flag.txt`: `4/Dinosaure.txt:flag.txt` and a recycled copy `$R2N8R8J.txt:flag.txt`.
- Both ADS streams contain the exact candidate `flag-6b96e212b3f85968db654f7892f06122`. `solve/attempt-codex-01/solve.sh` reproduces it from the ZIP with a fresh nonce; candidate is recorded exactly as recovered, lowercase prefix included.
