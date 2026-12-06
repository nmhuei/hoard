# ghidra gangster edition  ·  Rev

## Challenge

> at three in the morning, my decompiler started talking to me. drop in a binary, and you'll see...
>
> NOTE: This challenge only works on 64-bit Windows. Built/tested on Windows 11 25H2 (Win10 should work too).

## Handout

```
handout/
├── Extensions/
│   ├── Ghidra/
│   └── IDAPro/
├── GPL/
│   ├── DMG/
│   ├── DemanglerGnu/
│   ├── Icons/
│   ├── licenses/
│   ├── nativeBuildProperties.gradle
│   ├── nativePlatforms.gradle
│   ├── settings.gradle
│   ├── utils.gradle
│   └── vsconfig.gradle
├── Ghidra/
│   ├── Configurations/
│   ├── Debug/
│   ├── Extensions/
│   ├── Features/
│   ├── Framework/
│   ├── Processors/
│   ├── .dbDirLock
│   ├── application.properties
│   └── patch/
├── docker/
│   ├── Dockerfile
│   ├── Dockerfile.dockerignore
│   ├── README.md
│   ├── build-docker-image.sh
│   └── entrypoint.sh
├── licenses/
│   ├── Apache_License_2.0.txt
│   ├── Apache_License_2.0_with_LLVM_Exceptions.txt
│   ├── BSD-2-ATLASSIAN.txt
│   ├── BSD-2-ORACLE.txt
│   ├── BSD-3-APPLE.txt
│   ├── BSD-3-CAPSTONE.txt
│   ├── BSD-3-GOOGLE.txt
│   ├── BSD-3-GRUVER.txt
│   ├── BSD-3-HAMCREST.txt
│   ├── BSD-3-JUNG.txt
│   ├── BSD-3-ORACLE.txt
│   ├── BSD-3-PARR-HARWELL.txt
│   ├── BSD-3-PSUTIL.txt
│   ├── BSD.txt
│   ├── Bouncy_Castle_License.txt
│   └── … (+22 more)
├── server/
│   ├── ghidraSvr.bat
│   ├── jaas.conf
│   ├── jaas_external_program.example.sh
│   ├── server.conf
│   ├── svrAdmin.bat
│   ├── svrInstall.bat
│   ├── svrREADME.md
│   └── svrUninstall.bat
├── support/
│   ├── GhidraGo/
│   ├── eclipse/
│   ├── gradle/
│   ├── LaunchSupport.jar
│   ├── README_createPdbXmlFiles.txt
│   ├── analyzeHeadless.bat
│   ├── analyzeHeadlessREADME.md
│   ├── bsim.bat
│   ├── buildExtension.gradle
│   ├── buildGhidraJar.bat
│   ├── buildGhidraJarREADME.txt
│   ├── convertStorage.bat
│   ├── createPdbXmlFiles.bat
│   ├── debug.log4j.xml
│   ├── ghidra.ico
│   └── … (+8 more)
├── LICENSE
├── bom.json
└── ghidraRun.bat
```

## Analysis

- Offline handout: a tampered Ghidra build ("Ghidra Gangster Edition", `application.version=12.2`, build 2026-05-26). Full modified Ghidra 12.2_DEV distribution; originally distributed via Google Drive / transfer.it mirror.
- Intended mechanic: launch this Ghidra on Windows, decompile a function — the decompiler "talks back" (flag delivery via injected decompiler output).
- Only the win_x86_64 native decompiler is modified: `Ghidra/Features/Decompiler/os/win_x86_64/decompile.exe` (PE32+ x86-64), retampered 2026-05-28 21:17 — two days after the rest of the build.
- Injected payload strings clustered near `~0x21c7b0` in `decompile.exe`: function-name taunt, size taunt, block-count taunt.
- Operator solved via ChatGPT analysis of the `decompile.exe` disassembly; `recover_flag.py` reproduces the flag byte-for-byte from the handout binary (verified 2026-05-31).

## Dead ends

- Forensic distro-wide sweep for planted target/project/notes/scripts (magic-byte + mtime + content grep): negative. Only fingerprints = decompile.exe tamper + `x86-64.sla.lock` touched 2026-05-28 20:34.
- ctx check-slot page `0x1402c45a0..e0` has zero refs → checks never pass, chunk3 key = SHA256(0^16). No MD5 constants in binary; masks are decoupled.
- Thematic name brute (23.8k candidates) vs c0 AES-oracle + SHA256[:16]: 0 hits.
- Wordlist brute (rockyou 14.3M + raft-large-words, ~30.8M unique keys) vs c0 grey{ oracle + c1 printable oracle: 0 hits.
- Ghidra headless metadata from 7 local handout binaries (2,196 functions) against c0/c1/c2 AES oracle + chunk3 pairs: 0 hits.
