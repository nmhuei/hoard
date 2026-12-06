#!/bin/sh
set -eu

cd /work
bin=solve/attempt-codex-01/extracted/IntroToSparc
out=solve/attempt-codex-01/r2_analysis.txt

r2 -q -a sparc -b 32 -e asm.arch=sparc -e asm.bits=32 -e cfg.bigendian=true -e scr.color=false -A "$bin" <<'EOF' | tee "$out"
e asm.bytes=true
afl
pdf @ sym.main
pdf @ sym.show_flag
pxw 0x100 @ sym.main
pxw 0x100 @ sym.show_flag
ps @ 0x10540
ps @ 0x10548
ps @ 0x10558
q
EOF
