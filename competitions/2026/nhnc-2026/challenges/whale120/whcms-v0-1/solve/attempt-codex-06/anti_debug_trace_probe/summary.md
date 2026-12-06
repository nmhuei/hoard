# Anti-Debug Trace Probe

- qemu rc: `124` socket_created: `True`
- strace rc: `86` socket_created: `False`

## QEMU Interesting Lines
- `13 openat(-100,"/proc/self/status",O_RDONLY) = 9`
- `13 openat(-100,"/proc/self/maps",O_RDONLY) = 9`
- `13 unlink("/work/solve/attempt-codex-06/anti_debug_trace_probe/qemu.sock") = -1 errno=2 (No such file or directory)`
- `13 bind(9,{sun_family=AF_UNIX,sun_path="/work/solve/attempt-codex-06/anti_debug_trace_probe/qemu.sock"}, 110) = 0`
- `13 chmod("/work/solve/attempt-codex-06/anti_debug_trace_probe/qemu.sock",0600) = -1 errno=22 (Invalid argument)`

## strace Interesting Lines
- `19    +++ exited with 86 +++`
