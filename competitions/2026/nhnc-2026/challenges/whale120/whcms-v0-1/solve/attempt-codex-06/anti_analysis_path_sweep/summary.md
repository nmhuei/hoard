# Anti-Analysis Path Sweep

- early-exit words: `['qemu', 'gdb', 'lldb', 'radare2', 'frida', 'valgrind']`
- listening words: `['clean', 'trace', 'ghidra', 'r2', 'binwalk', 'xxd', 'strings', 'strace', 'ltrace', 'STOP_ANALYSIS_NOW', 'analysis_stopped']`

## Cases
- `clean` rc `124` socket `True` exit86 `False`
- `trace` rc `124` socket `True` exit86 `False`
- `qemu` rc `86` socket `False` exit86 `True`
- `gdb` rc `86` socket `False` exit86 `True`
- `lldb` rc `86` socket `False` exit86 `True`
- `ghidra` rc `124` socket `True` exit86 `False`
- `r2` rc `124` socket `True` exit86 `False`
- `radare2` rc `86` socket `False` exit86 `True`
- `binwalk` rc `124` socket `True` exit86 `False`
- `xxd` rc `124` socket `True` exit86 `False`
- `strings` rc `124` socket `True` exit86 `False`
- `strace` rc `124` socket `True` exit86 `False`
- `ltrace` rc `124` socket `True` exit86 `False`
- `frida` rc `86` socket `False` exit86 `True`
- `valgrind` rc `86` socket `False` exit86 `True`
- `STOP_ANALYSIS_NOW` rc `124` socket `True` exit86 `False`
- `analysis_stopped` rc `124` socket `True` exit86 `False`
