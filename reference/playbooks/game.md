# game — playbook (game-hacking / game-rev)

> `source sandbox/env.sh` first — Game needs `DOTNET_ROOT` + `DOTNET_ROLL_FORWARD=LatestMajor` (.NET 8
> runtime via .NET 9 SDK). Run untrusted game binaries in the sandbox. Self-verify via MCP `verify_flag`.
> Flag: `SEKAI{...}`. (D8: Game is a standalone Sekai category, NOT folded into Reverse.)

## By engine / artifact
- **Unity — IL2CPP** (compiled C++): `Il2CppInspectorRedux` / `Il2CppDumper` (recover types from
  `GameAssembly.dll` + `global-metadata.dat`) → load the dummy DLLs / read the dump. `cpp2il` alt path
  (its "OSX" asset is a Linux ELF → run in sandbox).
- **Unity — Mono**: `ilspycmd` decompiles `Assembly-CSharp.dll` straight to C#.
- **Unity assets**: `AssetRipper` / `uabea` (Ubuntu build → sandbox) to extract assets/scripts/scenes.
- **Godot**: `GDRE Tools` (gdsdecomp) to unpack `.pck`/`.exe` and decompile GDScript bytecode.
- **Unreal**: pak extraction; UE4SS / blueprint dumping; FModel-style asset reads.
- **Dynamic instrumentation**: `frida` 17 + `ya-frida-mcp` (39 tools) — hook methods, dump memory, patch
  checks at runtime. Memory scanning: `scanmem` (image).

## Method
1. Identify engine (file layout: `GameAssembly.dll`+`global-metadata.dat`=IL2CPP; `Assembly-CSharp.dll`=
   Mono; `.pck`=Godot; `.pak`=Unreal). 2. Static-recover the logic (dump/decompile). 3. Find the flag
   check / win condition. 4. Solve statically (reimplement/invert) or dynamically (Frida hook/patch).
