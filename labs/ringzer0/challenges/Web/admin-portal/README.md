# Admin Portal  ·  2 points  ·  Web

## Challenge
RingZer0 practice challenge — **Web**, worth **2** points · author **Mr.Un1k0d3r**. [Challenge page](https://ringzer0ctf.com/challenges/104) (login required).

> Username Password

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- Codex attempt 01 confirmed public API metadata for challenge 104 and found approved writeup IDs, but public API/routes do not expose writeup bodies or a flag candidate.
- Unauthenticated `/challenges/104` redirects to RingZer0 login; the likely next step is authenticated page inspection with a repaired Codex Chrome extension or approved `RINGZERO_COOKIE`/`PHPSESSID`.

## Dead ends
- Narrow standalone-service guess `http://challenges.ringzer0ctf.com:10104/` and legacy aliases refused connections; this does not look like a separate `10000+id` service.
- Public searches and cloned public writeup repos covered adjacent RingZer0 Web/SQLi/JavaScript challenges but did not reveal an Admin Portal/challenge 104 flag candidate.
