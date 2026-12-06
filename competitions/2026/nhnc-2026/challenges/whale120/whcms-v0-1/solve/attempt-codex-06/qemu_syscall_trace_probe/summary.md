# QEMU Syscall Trace Probe

- trace lines: `332`
- interesting syscalls: `6`

## Client Receives
- `frames_bad_auth_then_process.client.jsonl`: `['{"type":"ready"}', '{"type":"auth","ok":false}', '{"type":"error","message":"not allowed"}']`
- `frames_message_and_process.client.jsonl`: `['{"type":"ready"}', '{"type":"error","message":"auth required"}', '{"type":"error","message":"not allowed"}']`
- `frames_unauth_process.client.jsonl`: `['{"type":"ready"}', '{"type":"error","message":"not allowed"}']`

## Interesting Syscalls
- `15 clone(CLONE_CHILD_CLEARTID|CLONE_CHILD_SETTID|0x11,child_stack=0x0000000000000000,parent_tidptr=0x0000000000000000,tls=0x0000000000000000,child_tidptr=0x0000004001ecca10) = 23`
- `15 clone(CLONE_CHILD_CLEARTID|CLONE_CHILD_SETTID|0x11,child_stack=0x0000000000000000,parent_tidptr=0x0000000000000000,tls=0x0000000000000000,child_tidptr=0x0000004001ecca10) = 0`
- `15 clone(CLONE_CHILD_CLEARTID|CLONE_CHILD_SETTID|0x11,child_stack=0x0000000000000000,parent_tidptr=0x0000000000000000,tls=0x0000000000000000,child_tidptr=0x0000004001ecca10) = 27`
- `15 clone(CLONE_CHILD_CLEARTID|CLONE_CHILD_SETTID|0x11,child_stack=0x0000000000000000,parent_tidptr=0x0000000000000000,tls=0x0000000000000000,child_tidptr=0x0000004001ecca10) = 0`
- `15 clone(CLONE_CHILD_CLEARTID|CLONE_CHILD_SETTID|0x11,child_stack=0x0000000000000000,parent_tidptr=0x0000000000000000,tls=0x0000000000000000,child_tidptr=0x0000004001ecca10) = 31`
- `15 clone(CLONE_CHILD_CLEARTID|CLONE_CHILD_SETTID|0x11,child_stack=0x0000000000000000,parent_tidptr=0x0000000000000000,tls=0x0000000000000000,child_tidptr=0x0000004001ecca10) = 0`
