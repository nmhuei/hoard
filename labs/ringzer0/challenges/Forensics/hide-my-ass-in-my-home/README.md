# Hide my ass in my home!  ·  2 points  ·  Forensics

## Challenge
RingZer0 practice challenge — **Forensics**, worth **2** points · author **Cedrick Chaput**. [Challenge page](https://ringzer0ctf.com/challenges/65) (login required).

> Download the file MD5 sum: 68789bfba0a2a675cab56db26e5d5bba

## Handout
```
handout/
└── 68789bfba0a2a675cab56db26e5d5bba.zip
```

## Analysis
- `attempt-codex-01`: The ZIP is a home-directory snapshot. The flag material is in `.me.swp`, a Vim swap file for `~test/me`; clean sandbox extraction recovers raw `Flag-1s4g76jk89f`, normalized to RingZer0 candidate `FLAG-1s4g76jk89f`.
