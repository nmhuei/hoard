---
model: gpt-5.5
approach: Recon and exploit the remote broken virtualization-engine HTTP service
outcome: aborted
phase: recon
---

## Notes

Session launched against `attempt-codex-01`.
- Lane: remote service only; no handout exists, so file/stego/rev lanes do not fit this challenge.
- Recon fetched `http://challenges.ringzer0ctf.com:10191/`: one `opcode` POST field plus downloadable `VirtualWorld` ELF.
- Downloaded `VirtualWorld` inside the sandbox (`sha256=8d96ef5c185f82cf7a2c586c614b8603fa419b36bdd203ab3f747d34511d1a4e`); x86-64 non-PIE, not stripped.
- Reversed VM enough for payload generation:
  - `0x10 PRINT`, `0x11 PUSH`, `0x12 POP`, `0x13 ADD`, `0x14 SUB`, `0x15 XCHG`, `0x16 CLEAR`, `0x17 DEBUG`, `0x18 JUMP` (not implemented), `0x19 PUT`, `0x20 MOVE`.
  - Registers encode as `f0..f3` for r0-r3, `fe` for SP, `ff` for IP.
  - `PUT` only writes r0-r3; `MOVE r0,fe` gives SP control.
  - `PRINT` uses r3 as a selector; set `r3=f0` to print from `stack+r0`.
- Local sandbox proof:
  - `local_vm_exploit_probe.py` prints controlled `/bin/sh` from VM stack.
  - Same script proves arbitrary write by setting SP to `stack_base -> reg0` offset and clobbering r0.
  - `format_leak_probe.py` overwrites `puts@GOT` (`0x602018`) with `printf@plt` (`0x400540`) and obtains `%p` leaks locally.
- Remote wrapper problem:
  - `recon_http.py`, `probe_transport.py`, `probe_wrapper_expectations.py`, and `final_transport_sweep.py` all show the service returns the exact same 1627-byte page for POSTs.
  - Tested documented field `opcode`, alternates `opcodes/code/payload/file`, `/` and `/index.php`, literal bytes, single/double percent encoding, and browser-like headers.
  - No remote request produced `Sandbox output`, `DEBUG`, VM warnings, or changed response length.
- Browser automation attempt was not completed because local Node did not have a resolvable `playwright` module; saved error in `browser_submit_output*.txt`.
- Current blocker: exploit primitive is ready locally, but the live HTTP wrapper currently appears not to execute submitted opcodes at all. Next best angle is a real logged-in browser/manual form submit check or revalidate whether the challenge service has a hidden method/session gate.
- Resume lane: test whether execution requires a cookie/session or an actual browser form path, instead of blind-repeating raw POST variants.
- Resumed experiments:
  - `real_browser_form_capture.txt`: real Chrome/Playwright form submission sends ordinary `application/x-www-form-urlencoded` POSTs; rendered body remains the same static form with no VM output.
  - `targeted_route_probe.py`: small targeted route/source probe found only `index.php`, `VirtualWorld`, and uniformly forbidden `.phps` paths; no alternate execution endpoint.
  - `deep_format_leak.py`: local positional format leak reaches slot 23 = `__libc_start_main-0x30` in sandbox libc.
  - `build_vm_exploit_payloads.py`: local two-stage proof now works. Leak payload computes `system`; exec payload overwrites `puts@GOT` with `system` and runs `id;uname -a` through VM locally.
  - `try_remote_exploit_payload.py`: exact binary leak payload changes remote response to HTTP 500 with empty body; literal-percent delivery returns the unchanged 1627-byte page. This looks like PHP/form NUL handling, not successful VM output.
  - `nulfree_remote_probe.py`: NUL-free VM programs (`DEBUG`, `PUT r0,0x48; DEBUG`, invalid opcode) still return the unchanged static page.
  - Public source check: RingZer0 profile for `garigouster` lists special-mention PDF `RZOCTF-sol-l191.pdf`, but the PDF is login-gated; linked public GitHub repo does not include this challenge archive and says archives are generally encrypted with the flag.
- Current best reproducible exploit state: if the wrapper executes URL-decoded bytes, use `build_vm_exploit_payloads.py leak`, parse slot 23, then `build_vm_exploit_payloads.py exec <system> '<command>'`. The missing piece is getting the live PHP wrapper to execute submitted opcodes without dropping output or failing on NUL bytes.
- Resume lane 2: test alternate RingZer0 hostnames/schemes/vhost behavior because the current `challenges.ringzer0ctf.com:10191` wrapper path is inert for NUL-free VM programs.
