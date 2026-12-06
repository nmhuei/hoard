#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"
rm -rf extracted
mkdir -p extracted logs
unzip -q ../../handout/funnygame.zip -d extracted

{
  echo "== tree =="
  find extracted -maxdepth 4 -type f | sort
  echo
  echo "== file types =="
  file extracted/FunnyGame.exe extracted/GameAssembly.dll extracted/FunnyGame_Data/il2cpp_data/Metadata/global-metadata.dat
  echo
  echo "== app info =="
  sed -n '1,80p' extracted/FunnyGame_Data/app.info 2>/dev/null || true
  echo
  echo "== boot config =="
  sed -n '1,120p' extracted/FunnyGame_Data/boot.config 2>/dev/null || true
  echo
  echo "== scripting assemblies =="
  sed -n '1,200p' extracted/FunnyGame_Data/ScriptingAssemblies.json 2>/dev/null || true
  echo
  echo "== suspicious strings =="
  strings -a extracted/GameAssembly.dll extracted/FunnyGame_Data/il2cpp_data/Metadata/global-metadata.dat \
    | grep -Eai 'R3CTF|flag|ctf|secret|key|win|lose|score|coin|player|game|funny|http|socket|ws|tcp|udp|localhost|challenge' \
    | sort -u | head -n 400
} | tee logs/recon_il2cpp.txt
