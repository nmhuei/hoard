# definitely-not-a-web-chal  ·  Pwn

## Challenge

_ret2shell challenge id `14` · game 1 · score 1000 (initial 1000, decay 30, min 100)_
_Category inferred (R3CTF does not disclose categories) — organiser label unknown; discipline set at solve time._

### definitely-not-a-web-chal

Remote OBO Nday in PHP, it is already well documented, so nothing could go wrong, right?

## Handout

`to-player.zip` → index.php, php.ini, readflag.c, Dockerfile, init.sh, **metadata-ro.patch + heap-isolation.patch** (PHP-src patches). PHP off-by-one Nday, 'well documented'.

**Remote:** spin up via `POST /api/game/1/challenge/14/instance`, then `GET /api/game/1/instance` → `exposed_ports[].address`. See comp README 'ret2shell API map'.

## Analysis

- Codex attempt 01 proved the `md5_file($_POST['file'])` sink supports a blind PHP filter file-read oracle: `data:,abc` leaks as `YWJj`, and 14x `convert.iconv.L1.UCS-4` gives a reflected OOM oracle. The target is the glibc iconv CVE-2024-2961/CNEXT lane, but allocator hardening is material.
- Codex attempt 02 found a patch-aware writable callback target for a post-arbitrary-write final stage: `sapi_module.log_message` is in writable BSS at PIE offset `0x181d128` (`sapi_module + 0x88`); the current worker PIE base leaked as `0x57db45200000`, giving slot `0x57db46a1d128`. Direct `system(log_message)` is not enough because shell parsing is blocked by the literal `md5_file(` prefix, so the next final-stage lane should look for a parse-safe payload, an argument-shuffling gadget, or a one-gadget.
- Stronger Codex attempt 02 final-stage target: `sapi_module.read_post` at PIE offset `0x181d110` (`0x57db46a1d110` for the leaked worker) receives the raw POST buffer as arg0 before parsing. If an arbitrary write can persist across FPM requests, setting `read_post = libc.system` and sending a second raw POST body beginning `/readflag > /home/work/scripts/.x; chmod 644 /home/work/scripts/.x #\0` should avoid the `md5_file(`/HTML parsing problems. Exact pinned-base libc extracted locally: build id `c289da5071a3399de893d2af81d6a30c62646e1e`, `system` offset `0x50d70`.

## Dead ends

- Stock Ambionics blind CNEXT RCE fails at heap alignment under the supplied patches. Codex attempt 01 scanned alignments `0..259` without grooming and a JSON-groom matrix (`g400` 1..128, `g30` 16..850, `pad` 128..8192 over alignments 96..111); all alignment predicates stayed false. Simple app-edge probes (`key[]`, null/list/string submit, `phar://`, `expect://`) also did not yield execution.
- Codex attempt 02 closed several non-CNEXT shortcuts: multipart upload/session-progress and `/proc/self/fd/0..63` did not expose uploaded bytes; deep/over-limit POST “userinput zone poison” did not change selected CNEXT alignment predicates; `ub_write -> system` and simple `log_message -> system` newline/command-substitution payloads fail under shell parsing.
- Codex attempt 02 also closed URL-wrapper request-splitting and local-wrapper shortcuts: no `gopher://`/`dict://`, FTP to local FPM fails, and `%0d%0a` stays inside HTTP wrapper paths; `default_post_reader` is not a clean controlled-arg callback sink. Offset-based `/proc/self/maps` leak probes did not recover libc base.
