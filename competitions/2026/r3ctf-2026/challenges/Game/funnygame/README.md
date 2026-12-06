# FunnyGame  ·  Game

## Challenge

_ret2shell challenge id `23` · game 1 · score 1000 (initial 1000, decay 30, min 100)_
_Category inferred (R3CTF does not disclose categories) — organiser label unknown; discipline set at solve time._
_Added mid-event (announced ~10:xx 4 Jul, alongside `lift` being pulled for a fix)._

### FunnyGame

A fun game challenge

## Handout

`funnygame.zip` (see below).

## Analysis

- Codex attempt 01 identified the handout as a Windows Unity 6000.4.9f1 IL2CPP game with metadata v39. The custom Assembly-CSharp surface is `ApproachRingAudit`, `ChartFalseVault`, `ChartLaneMath`, `ChartLongHashGate`, `ChartRuntimeBootstrap`, and `TimingWindowNode00` through `TimingWindowNode63`.
- Likely solve path: UI `hiddenInput` feeds `ChartRuntimeBootstrap.CheckHiddenValue`, then `ChartLongHashGate.TryOpen`; successful validation appears to reach `ChartFalseVault.Touch` and cached result/display plumbing. The most useful static targets are `ChartLongHashGate.TryOpen` after `0x1807fc5c0`, `ChartLongHashGate.SameDigest`, and static fields around `ChartSignature`/`ApproachSalt`/`CachedResultBlob`.

## Dead ends

- Direct literal/asset scans found no `R3CTF{...}` flag. Timing seal labels and suffixes are recoverable, but simple XOR/hash/AES-style guesses over the seal suffixes and private 64-hex constants did not decode a flag.
- Bundled Cpp2IL autodetects Unity `6000.4.9` but aborts on IL2CPP metadata v39 (`supports 24-29, got 39`), so this attempt used custom metadata parsing and manual disassembly instead.
- Visual/LSB-plane lane: UnityPy texture dump, carved executable PNGs, direct channel bitstream extraction, OpenCV QR/contact-sheet inspection, 10x35 grid decoding of `Texture2D_34_34`, and zsteg `-a` found no flag-like `R3CTF`/`grey`/`flag` payload; assets were Unity UI/font/default textures, icon images, noisy planes, or non-decoding chart-grid bits.
- File-carving/container, audio/temporal, transform-domain, and Unity serialized-state lanes: custom magic/decompression/PE-resource carving, binwalk/foremost/7z, UnityPy `AudioClip` extraction, FFT/DCT/byte-heatmap probes, and serialized MonoBehaviour/TextAsset dumps found no hidden archive/audio/transform/scene-state payload beyond standard Unity resources and custom MonoScript declarations.
- Corrected IL2CPP method-pointer/field-static lane: `method_index_resolve.py`, `static_field_xref.py`, and radare2 slices fixed the v39 method-index mapping and named static-field offsets, but the reachable `ChartLongHashGate`/`ChartLaneMath`/`DecodeCachedResult` code at the corrected addresses reduced to runtime/static-field buffer-copy wrappers and did not reveal initialized cached bytes or a digest preimage.
- Tool-fingerprint, PE/PDB metadata, keyed-payload, hash-corpus statistical, and FunnyGame OSINT lanes: sandbox lacks modern v39-aware dumpers (`Il2CppDumper`/`Cpp2IL`/`il2cppinspector` absent), RSDS PDB GUID/path search found no public symbols, metadata reference/window scans and ordered 64-hex bit-plane/delta streams had zero flag-token hits, and public Geometry Dash/GDBrowser `FunnyGame` profile/level data had no concrete tie-back to the Unity payload.

> _Note: handout `funnygame.zip` is gitignored (size >GitHub limit) — re-download from the platform._
