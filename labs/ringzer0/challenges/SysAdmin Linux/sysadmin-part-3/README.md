# SysAdmin Part 3  ·  1 point  ·  SysAdmin Linux

## Challenge
RingZer0 practice challenge — **SysAdmin Linux**, worth **1** point · author **Mr.Un1k0d3r**. [Challenge page](https://ringzer0ctf.com/challenges/152) (login required).

> Dig for flag. User: architect Password: architect password found in previous challenge ssh challenges.ringzer0ctf.com port 10152

Connect / go to:
- https://ringzer0ctf.com/ssh://challenges.ringzer0ctf.com:10152

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- Part 3 `architect` SSH password is the base64-decoded CIFS password from part 2 `/etc/fstab`: `FLAG-232f99b4178bdc7fef7eb1f0f78831f9`.
- SSH as `architect` on port `10152`; `/var/www/index.php` is readable and contains MySQL credentials `arch:asdftgTst5sdf6309sdsdff9lsdftz` for database `arch`.
- `mysql -h 127.0.0.1 -u arch -p... -NBe 'use arch; select * from flag;'` returns candidate `FLAG-55548fdb24a6ef248d8fdfde2720f6bd`, reproduced by `solve/attempt-codex-01/verify_candidate.sh` with nonce `codex-verify-1783014715-27566`.

## Dead ends
- Do not use part 2 `oracle:/home/oracle/flag.txt` or `encflag.txt.enc` as the part 3 SSH password; both decoded/decrypted values are valid-looking `FLAG-...` strings but do not authenticate as `architect` on port `10152`.
