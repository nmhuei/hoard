---
model: GPT-5 Codex
approach: ingest returned handoff, validate fresh EMF leak probes locally, correlate the new leak with qdb table/lib bases, and test whether the global-target write lane can become RCE
outcome: stuck - found a stronger TRANSPARENTBLT process-memory leak that discloses libPDFNetC/base and handle-table-adjacent pointers, but CREATEPEN/EXTCREATEPEN slot copies still do not provide a controlled code-pointer write or /readflag execution
phase: blocked
---

## Notes

- Ingested `/Users/jeromequeck/Downloads/pwnable-document-fabricator-handoff.zip`; it landed `attempt-gpt-03` through `attempt-gpt-06` and appended the GPT notes to the challenge README.
- Local service `pwndoc:local` was already running on `127.0.0.1:18090`; sanity TXT conversion returned a valid PDF. From `sandbox/box`, the service is reachable as `http://host.docker.internal:18090`.
- Ran `solve/attempt-gpt-05/local_probe_runner.py` inside `sandbox/box` against the local service. Result: `SMALLTEXTOUT`, `POLYTEXTOUT`, and `ALPHABLEND` OOB variants did not return target markers, but `TRANSPARENTBLT` with OOB `offBitsSrc` returned `TRANS_BITS_OOB_MARKER` as RGB-tripled bytes in the PDF image stream. This confirms a fresh record-adjacent bitmap OOB-read/echo primitive, not RCE by itself.
- Validated `attempt-gpt-04`'s `EXTCREATEPEN` user-style count OOB locally. `extpen_userstyle_oob.emf` returns a PDF dash array with marker-derived dwords such as `2004318071`, `1094795585`, `1111638594`, `1128481603`, `1145324612`, `1364349780`, and `1633837924`. This is another returned-PDF OOB read, still not execution.
- Added `probe_transparentblt_memory.py` and swept `TRANSPARENTBLT.offBitsSrc` beyond the EMF record. This leaks process memory, not just attacker-adjacent records. Local outputs include stack/heap-looking qwords, `/tmp/pdftron/Trn-*` paths, font strings, and pointer-bearing chunks. Artifacts: `work/transparentblt-memory/summary.json`, `work/transparentblt-memory/leak_qwords.json`, `work/transparentblt-memory-wide/summary.json`, and `work/transparentblt-memory-wide/leak_ptrs.json`.
- Added `probe_tb_tablebase_corr.py` plus `work/qdb_tablebase_convert.sh` for same-run qdb correlation. With `tb_corr_p14336.emf`, the returned PDF leaks `0x40387e4690` (known `cow_small_vtable`, so `libPDFNetC.so` base = leak - `0x3fe4690`) and `0x405000f890`, which matched `table_base + 0x17f0` in that qdb run (`table_base=0x405000e0a0`). This is the best new primitive: a two-request remote exploit can likely recover both PDFNet base and handle-table base if the process stays alive.
- Tested the returned handoff's global-target idea against the correlated bases. The signed handle can be computed, but forced-slot qdb sampling shows late GOT/vtable writes die before the useful field: the copy path reads vector/COW metadata at the forced destination and aborts before `qword_190`/late fields. Example artifact: `work/force_system_got_q190.log`.
- Dumped normal `CREATEPEN` and `EXTCREATEPEN` slot contents under qdb (`work/slot-control/*.log`, `work/ext-slot-control/*.log`). Controlled style, width, brush style, hatch, and user-style entries do not survive as an arbitrary low dword in the destination slot. The reachable fields are mostly fixed values, default COW vtables (`0x40387e4690`), slot-relative heap pointers, and IEEE doubles derived from color/width.
- Static follow-up found direct state writers such as `libPDFNetC.so+0x1b9ed20` that write to `selected_handle*0x1a8 + 0x120/+0x128` without the same late slot-copy path. They are not enough for exploitation: their handle comes from the SELECTOBJECT/current-state slot, and SELECTOBJECT bounds-checks `1 <= handle <= signed nHandles` before updating that state, so this does not become a signed arbitrary global write. The written values are also `cvtsi2sd` doubles, not controlled code pointers.
- No traffic was sent to the operator-supplied live host `https://pwnable-doc-a4a4242ca5a1.instancer.sekai.team`; all tests in this attempt were local-only.

## Result

- No local `/readflag` execution.
- No `SEKAI{...}` candidate.
- No live exploit attempt.

## Next Lane

- The best remaining route is to use `TRANSPARENTBLT` as the first-stage info leak, then look for a separate write primitive or a different EMF object family whose early copy fields can carry a controlled low dword/code pointer. The current `CREATEPEN`/normal `EXTCREATEPEN` global-target lane is not enough: it can compute addresses, but it cannot write a useful controlled function pointer before allocator/COW checks fire.
