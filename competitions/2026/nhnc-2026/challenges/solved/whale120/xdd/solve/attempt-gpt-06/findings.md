---
model: gpt-5.5
approach: native folio.so data-pointer/terminator corruption search, distinct from prior memo-length over-read and browser/CSP lanes
outcome: aborted
phase: stuck
---

## Notes

Session launched against `attempt-codex-06`.

- Iteration 1 start: `solve/INBOX.md` absent. Prior closed lanes cover file carving, nonce parser/alignment, CSP/header mutation, no-script browser fetches, same-origin resource/MIME tricks, crash artifacts, PHP return-array boundary, and live empty-memo direct over-read through `0x7800`. New angle: inspect and exercise `folio.so` at the native allocation/write level for corruption of returned string value pointers or terminators, not just the known returned-memo length overwrite.
- Iteration 1 result: saved and ran `path_info_carrier_alignment.py` against a fresh live instance `http://nhnc2.whale-tw.com:10003/`. It tested 114 long `/view.php/<carrier>?id=...` variants across target lengths `0x1800..0x7800` and pads `0..2304`; every response was the same 404 body (`236` bytes), with no marker, CSP, or nonce leakage. PATH_INFO does not reach `view.php` on the live Apache config, so it cannot be used as the missing heap carrier.
- Iteration 2 result: saved and ran `route_carrier_forms.py` against the same instance. Plain `/view.php` and `/view.php/.;<carrier>` execute the PHP view; direct semicolon, semicolon slash, encoded semicolon, double-encoded slash, and encoded path-info variants return 403/404 before PHP. The dot-semicolon route is a new mapped request-URI carrier surface, but at target `0x1800` it leaked no marker/nonce/CSP.
- Iteration 3 result: saved and ran `dot_semicolon_target_scan.py`. The dot-semicolon route remains stable through target `0x7c00`; from `0x3000+` it leaks controlled `carry` at offset `12136`, and at larger pads/targets it leaks route-marker bytes around offsets `10256/10265` and `28229`. It still never leaked `Content-Security-Policy`, the active nonce, or `NHNC{...}`. This route is useful for carrier mapping but did not close the nonce/flag gap.
- Iteration 4 result: saved and ran `dot_semicolon_high_scan.py` on a fresh instance `http://nhnc2.whale-tw.com:10001/`. Dot-semicolon high targets `0x8000..0xffff` all disconnected with no response, matching the normal-route high-length ceiling; the route does not safely over-read farther into process memory.
- Iteration 5 result: saved and ran `dot_query_mix_scan.py`. Combining `/view.php/.;<carrier>` with extra query allocations can restore the same-response CSP/nonce leak while retaining controlled carrier bytes: examples include `pre_q_512` with `carry_pos=4173`, `tail_pos=4210`, `csp_text_pos=6093`, and `nonce_pos=6156`, and `many_64` with `carry_pos=2445`, `tail_pos=2480`, `csp_text_pos=4365`, `nonce_pos=4428`. No flag leaked.
- Iteration 6 result: saved and ran `dot_gap_grid.py`, moving `<script nonce='` to the end of the 255-byte carry window and sweeping query counts/sizes. When both controlled tail and active nonce were visible, the gap snapped to `3008` bytes; configurations that exposed query values near the gap lost the CSP/nonce leak, and larger URLs hit Apache `414`. No zero-gap or flag case was found.
- Iteration 7 result: saved and ran `chrome_leaked_stream_parser_oracle.py`, a local Chromium CSP parser oracle for synthetic leaked-CSP streams. The sanity exact nonce case executed, but all gap/leaked-CSP constructions (`nonce='...Content-Security-Policy...nonce-HEX'`, open-script attributes, `nonce=` without exact value, CSP token as attr name, nonced `data:` src with gap, and controlled suffix after nonce) produced no callback. Chrome is not the real Firefox reviewer, but this supports the existing parser dead end rather than opening a new path.
- Iteration 8 result: saved and ran `apache_error_reflection_probe.py`. CSP-less Apache 404/403/414 responses do not reflect the path or query at all: no marker, raw script, or escaped script appeared in any tested error body, so this does not bypass the nonce requirement.
- Iteration 9 result: saved and ran `cross_request_heap_residue_probe.py` and `cross_request_postonly_probe.py`. Same-connection `drop.php` GET can seed escaped marker bytes into later `view.php` over-reads, proving some cross-request heap residue is visible, but the useful `<script>` tail is escaped as `&lt;...&#039;`. POST-only does not leak the raw body; observed marker hits at `0x7800` were current request query/carry copies, not prior raw POST residue.

- (auto: session ended without finalizing — finalize-stale)
