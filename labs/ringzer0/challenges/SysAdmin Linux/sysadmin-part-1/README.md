# SysAdmin Part 1  ·  1 point  ·  SysAdmin Linux

## Challenge
RingZer0 practice challenge — **SysAdmin Linux**, worth **1** point · author **Cedrick Chaput**. [Challenge page](https://ringzer0ctf.com/challenges/89) (login required).

> Find Trinity password User: morpheus Password: VNZDDLq2x9qXCzVdABbR1HOtz ssh challenges.ringzer0ctf.com port 10089

Connect / go to:
- https://ringzer0ctf.com/ssh://challenges.ringzer0ctf.com:10089

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- SSH as `morpheus` and inspect visible processes. The intended leak is a root backup process containing Trinity's password as a command-line argument: `/root/backup.sh -u trinity -p Flag-7e0cfcf090a2fe53c97ea3edd3883d0d`.
- Candidate flag was reproduced in a fresh nonce-bound SSH run by `solve/attempt-codex-01/verify_candidate.sh`; status remains `solving` until operator submits on RingZer0.

## Dead ends
- Reading `/etc/shadow`, `/home/trinity`, and sudo paths is blocked. `morpheus` cannot run sudo, and obvious clue-derived passwords for other Matrix users did not authenticate.
