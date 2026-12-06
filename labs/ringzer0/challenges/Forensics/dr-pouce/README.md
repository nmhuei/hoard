# Dr. Pouce  ·  2 points  ·  Forensics

## Challenge
RingZer0 practice challenge — **Forensics**, worth **2** points · author **Cedrick Chaput**. [Challenge page](https://ringzer0ctf.com/challenges/103) (login required).

> Find in which city DR Pouce is keeped ! Then find who is the evil man? answer format : cityfirstnamelastname Download the file MD5 sum: 6a613824f82f8be411884a09e4689e84

## Handout
```
handout/
└── 6a613824f82f8be411884a09e4689e84.zip
```

## Analysis
- Codex attempt 01 extracted the ZIP in `sandbox/box`: `DR_Pouce.jpg` has GPS `44.646231, -63.573287` (Halifax, Nova Scotia), and `DR_Pouce.pdf` has PDF author metadata `Steve Finger`.
- The challenge answer is `halifaxstevefinger`; RingZer0-form candidate recorded in `meta.yml` is `FLAG-halifaxstevefinger` pending operator submission.
