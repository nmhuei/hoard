# Auth Slot Write Audit

- handler dump: `static/r2_handler_pdr_0x4150.txt`
- target hit count: `9`
- suspicious writes outside init/auth-success: `0`

## Auth Success Writes
- `0x5b03` username: `│ 0x00005b03      488d7c2464     lea rdi, [var_64h]                    ; char *s`
- `0x5b19` auth_flag: `│ 0x00005b19      c744246001..   mov dword [var_60h], 1`
- `0x5b34` role: `│ 0x00005b34      488dbc2484..   lea rdi, [var_84h]                    ; char *s`

## Suspicious Writes Outside Init/Auth Success
- none

## Process Gate Slice
- `0x49bc` `│ 0x000049bc      be05000000     mov esi, 5                            ; int64_t arg2`
- `0x49d3` `│ 0x000049d3      be06000000     mov esi, 6                            ; int64_t arg2`
- `0x4b13` `│ 0x00004b13      488d35f667..   lea rsi, str._type_:_error___message_:_not_allowed_ ; 0xb310 ; "{"type":"error","message":"not allowed"}" ; int64_t arg2`
- `0x52b0` `│ 0x000052b0      488d3d6981..   lea rdi, str.whale                    ; 0xd420 ; "whale" ; int64_t arg1`
