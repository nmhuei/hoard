#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
objdump -d -Mintel ./chal_sploit02.remote > full_disasm.out
grep -A140 '<debug_func>:' full_disasm.out
grep -A80 '<exec_func>:' full_disasm.out
grep -A70 '<main>:' full_disasm.out
grep -A240 '<init_server_wait_for_connect>:' full_disasm.out
