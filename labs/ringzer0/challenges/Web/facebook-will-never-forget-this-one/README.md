# Facebook will never forget this one  ·  3 points  ·  Web

## Challenge
RingZer0 practice challenge — **Web**, worth **3** points · author **Mr.Un1k0d3r**. [Challenge page](https://ringzer0ctf.com/challenges/85) (login required).

> Go to this challenge

Connect / go to:
- http://challenges.ringzer0ctf.com:10085/

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- Codex attempt 01: `api.php` parses the posted `xml` value and expands external entities when the entity system ID is an absolute path. Reading `/etc/passwd` with `<!DOCTYPE x [<!ENTITY xxe SYSTEM "/etc/passwd">]><date>&xxe;</date>` reveals the flag in the `nobody` GECOS field: `FLAG-Qjuus7dulxWvzYwkyEdW4qlN`.

## Dead ends
- `file://...` and PHP wrapper entity targets returned empty; the working XXE syntax was a bare absolute path such as `/etc/passwd`.
- Facebook crawler/debugger/share-cache routes did not expose the flag from this unauthenticated session.
