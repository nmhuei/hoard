# Qemu Gdbstub Gate Trace

- entry_seen: `True`
- hit_counts: `{}`
- auth_flag_values_logged: `[]`
- early_exit: `None`

## Client Responses
- `unauth_process`: `['{"type":"ready"}', '{"type":"error","message":"not allowed"}']`
- `bad_auth_then_process`: `['{"type":"ready"}', '{"type":"auth","ok":false}', '{"type":"error","message":"not allowed"}']`
- `member_then_process`: `['{"type":"ready"}', '{"type":"auth","ok":false}', '{"type":"error","message":"not allowed"}']`
- `admin_then_process`: `['{"type":"ready"}', '{"type":"auth","ok":false}', '{"type":"error","message":"not allowed"}']`

## First Gate Log Lines
- `ENTRY pc=0x4001839290 assumed_guest_pie_base=0x555555554000`
