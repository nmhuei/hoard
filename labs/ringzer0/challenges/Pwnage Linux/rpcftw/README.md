# RPCFTW!  ·  6 points  ·  Pwnage Linux

## Challenge
RingZer0 practice challenge — **Pwnage Linux**, worth **6** points · author **NSEC 2015**. [Challenge page](https://ringzer0ctf.com/challenges/182) (login required).

> User: rpc Password: rpc ssh challenges.ringzer0ctf.com on port 10182

Connect / go to:
- https://ringzer0ctf.com/ssh://challenges.ringzer0ctf.com:10182

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- `rpc:rpc` SSH on `challenges.ringzer0ctf.com:10182` lands in a container where the banner says the challenge is in `/opt` and the flag is `/opt/flag.txt`.
- `/opt/chal_rpc` is SUID `god-rpc` and registers ONC RPC program `0x1001337` version 1 on localhost. Procedure 1 takes two fixed 256-byte XDR char arrays: auth key `WeSpyOnU`, then a command string passed to `popen()`.
- Calling the local RPC service with auth `WeSpyOnU` and command `cat /opt/flag.txt` yields the candidate flag recorded in `meta.yml`.

## Dead ends
- Direct external TCP connection to the service port from the host is refused; run the RPC client from inside the SSH session against `127.0.0.1`.
