# The Vault  ·  3 points  ·  Pwnage Linux

## Challenge
RingZer0 practice challenge — **Pwnage Linux**, worth **3** points · author **Mr.Un1k0d3r**. [Challenge page](https://ringzer0ctf.com/challenges/325) (login required).

> User: agent Password: agent ssh challenges.ringzer0ctf.com port 10325

Connect / go to:
- https://ringzer0ctf.com/ssh://challenges.ringzer0ctf.com:10325

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- `/home/agent/vault` is setuid/setgid `vault`; `flag.txt` and `password.conf` are `0600 vault:vault`.
- The binary opens `password.conf` and `flag.txt` by relative path. Running it from a writable directory lets us provide our own `password.conf` and symlink `flag.txt` to `/home/agent/flag.txt`.
- The password comparison uses `strcmp` on a heap buffer read from `password.conf` without adding a terminator, so the controlled file must include an explicit NUL. The stdin buffer is partially overwritten later, so a short password such as `pw` is used.
- Self-verified candidate: `FLAG-59b132671959c3cd1e600b4ea8f9162a`.

## Dead ends
- Direct password guesses and argv-supplied passwords do not work; the program reads stdin and compares against `password.conf`.
