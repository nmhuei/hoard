---
model: gpt-5.5
approach: Static Unity IL2CPP metadata/code recovery, then targeted game-state/flag path analysis
outcome: no-flag
phase: exploit
---

## Notes

Session launched against `attempt-codex-01`.

- Initial read: handout is a Windows Unity IL2CPP game (`FunnyGame.exe`, `GameAssembly.dll`, `FunnyGame_Data/il2cpp_data/Metadata/global-metadata.dat`).
- Loop 1 inbox: empty.
- Static recon extracted the handout under `extracted/` and confirmed Unity 6000.4.9f1 with IL2CPP metadata version 39. Bundled Cpp2IL supports only metadata 24-29 and fails on v39.
- Asset scan found no literal `R3CTF{...}`. The custom Assembly-CSharp surface is `ApproachRingAudit`, `ChartFalseVault`, `ChartLaneMath`, `ChartLongHashGate`, `ChartRuntimeBootstrap`, and 64 `TimingWindowNodeXX` classes.
- Timing seal labels recovered from metadata/assets: indices 00-15 map to `ChartManifest/9A31`, `PerfectLedger/44F2`, `ReplayBuffer/A18C`, `TimingWindow/703D`, `ComboGate/E21B`, `TapRecorder/CC80`, `LatencyProof/11D7`, `RingPalette/92BE`, `AccuracySnapshot/4AF0`, `DifficultySeal/D65A`, `GhostChart/17CE`, `PackedChart/F013`, `AudioFingerprint/62A7`, `TapLedger/20B8`, `HiddenChartShard/AF44`, `LocalHint/981D`, then repeat with shifted seal families through 63.
- Custom metadata strings identify likely solve fields: `CachedResultBlob`, `ExpectedAccuracyCrc`, `hiddenInput`, `ChartSignature`, `ApproachSalt`, `LongLane`, and ten 64-hex compiler/private constants beginning `185B8437...`, `24E4EDC3...`, `2B435F2B...`.
- Method pointer array candidate at file offset `0x1fe4f48` maps the custom method indices. Regenerated `logs/custom_disasm.txt` covers `ChartLaneMath.*`, `ChartLongHashGate.*`, and `ChartRuntimeBootstrap.*`; several entries are generated accessors/setters, but the larger `ChartLongHashGate.TryOpen` and `ChartLaneMath.Signature` routines are real validation/decode plumbing.
- Generic tooling dead end: local Cpp2IL autodetects Unity `6000.4.9` but aborts with `Unsupported metadata version found! We support 24-29, got 39`.
- Static blob hash experiment did not find direct SHA-256 matches for the 64-hex private field names in `GameAssembly.dll`; those names are not simple SHA-256 of aligned RVA blobs.
- A Game specialist subagent independently confirmed the likely path: UI `hiddenInput` -> `ChartRuntimeBootstrap.CheckHiddenValue` -> `ChartLongHashGate.TryOpen` -> `ChartFalseVault.Touch`, with `CachedResultBlob` likely displayed only after the long hash gate opens.
- Headless Ghidra import/decompile of `GameAssembly.dll` was attempted inside the attempt directory with a 300s timeout. It timed out during analysis and did not produce useful pseudocode; log: `logs/ghidra_headless.log`.
- Helper-call experiment (`disasm_helper_calls.py`) showed the immediate callees around `ChartLongHashGate.TryOpen` are mostly IL2CPP generic/interface dispatch/runtime helpers (`0x1800023d0`, `0x18000c320`, `0x180002340`) rather than a standalone obvious hash primitive.
- Targeted static initializer/data pass showed `ChartRuntimeBootstrap.ChartSignature` copies static offset `+0x1c0`; `ApproachSalt`/related accessors read offsets `+0x120`, `+0x1a0`, `+0x200`, `+0x240`, `+0x180`, `+0x220`, `+0x260`, `+0x280`; `ChartLongHashGate` statics include `+0x140`, `+0x2f8`, `+0x300`, and `+0x320`. The nearby PE data windows at `0x2623a88`, `0x2613308`, and `0x25ec8c8` look like encoded/relocated IL2CPP metadata/data tables, not plaintext flag material.
- No verified candidate flag was recovered in this attempt. Best next concrete angle: recover IL2CPP v39 static field initialization accurately, then lift `ChartLongHashGate.TryOpen` plus `SameDigest` from the post-`0x1807fc5c0` body to derive the hidden input or decode key.
