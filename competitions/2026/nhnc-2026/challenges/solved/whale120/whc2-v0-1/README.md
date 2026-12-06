# WhC2 v0.1  ·  whale120 · 500 pts

## Challenge

How to hack a hacker, this is a good question!    
Btw, the remote C2 Server will restart every 15 minutes.

## Handout

- `c2`

## Analysis

- attempt-codex-04 decoded the Go stage2 and recovered its C2 task grammar: `getfile <remote> <local>`, `putfile <local> <remote>`, otherwise `/bin/sh -c <line>`. The config gate is not plaintext JSON; it uses libcrypto MD5/SHA256 plus AES-256-GCM, with extracted nonce `738b72d2bb9db8a8f0b3e244` and a 112-byte boxed config blob beginning `4e9653052dd6...`.
- **attempt-gpt-01 (external handoff) cracked the gate structure.** Outer `c2` = loader (`memfd`+`execveat` of embedded Go ELF = `c2_unpacked`, saved in that attempt). Client takes ONE CLI arg = *config-argument-string*; no config file on disk. Gate: `k=MD5(arg)` verified as `Q=k·G` on `y²=x³+x mod n`, `n=p1·p2` composite (`p1=289986320360674833854992671203042798443`, `p2=321397944124136343363425170402692546707`); `p1+1` smooth → Pohlig-Hellman/Williams p+1 recovered `MD5(arg)=c7dfd4bc16680c5822c0fc40b1349cb0`. **AES key = `SHA256(arg)`** (raw string, NOT of the digest) → the whole challenge reduces to the **MD5 preimage of `c7dfd4bc16680c5822c0fc40b1349cb0`**. Config JSON = `{base,cmd,down,up}`; `GET base+cmd`→cmd, `POST base+down`→getfile, `POST base+up`→putfile; env `RUN_ONCE=1`/`BASE_URL=` overrides. Helper `c2_re_tools.py --candidate/--wordlist` decrypts once the arg is found. Likely flag = attack the C2 **server**'s trust of the `filename` field (`up`/`down`) after config recovery; server restarts every 15 min → keep probes stateless.
- attempt-codex-05 recovered the raw config argument with bounded themed hashcat rules: `whalewhale`. Decrypted config: base `https://c2-www-web-where.whale-tw.com/`, endpoints `/cmd`, `/download`, `/upload`. Live server source `/app/app.js` was read via the filename bug: literal `..` is blocked in URL/raw JSON, but absolute paths are accepted, and JSON unicode escapes like `"\u002e\u002e/app.js"` bypass the raw-body filter. Confirmed arbitrary read of `/etc/passwd`, `/proc/self/environ`, and `/app/app.js`; `/cmd` is a rickroll command and `/download` lists only `status.txt`.
- attempt-codex-06 confirmed current write boundaries (`/app` and `/app/files` new writes fail; `/dev/shm` round-trips) and then, after the service recovered from a `/proc/self/fd/*` wedge, a fresh read of `/app/app.js` returned the self-verified candidate flag `NHNC{hey_boss_what_is_our_next_target?}`. Reproducer: `solve/attempt-codex-06/solve_flag.py`; nonce gate `codex06-verify-1783161699` passed with high confidence.

## Dead ends

- attempt-codex-04 tried raw JSON config variants and original-wrapper arguments in the sandbox; all single-argument invalid configs exit before any HTTP. Context/string candidates plus available system dictionaries did not decrypt the boxed config.
- attempt-gpt-01 tried local wordlists, binary-extracted strings, common config/path variants, and challenge-title variants for the MD5 preimage — none matched `c7dfd4bc16680c5822c0fc40b1349cb0`. Knowing the recovered *digest* (from the DLP) does NOT help decrypt — key is `SHA256(arg)` over the raw preimage string, so the preimage itself is still required.
- attempt-codex-05 checked common flag paths after arbitrary read (`/flag`, `/flag.txt`, `/app/flag*`, `/app/files/flag*`, `/home/node/flag*`, `/root/flag*`, `/run/secrets/*`), package/build context files, and themed names; no flag. Some special-file reads can wedge the Node fs worker pool until the 15-minute service restart, so future probes should avoid broad `/proc`/secret paths and use short timeouts.
- attempt-codex-06 found that `/proc/self/fd/1`/`/proc/self/fd/2` writes are not a useful RCE path; they can wedge the live service and should be avoided except as a last-resort destructive probe.
