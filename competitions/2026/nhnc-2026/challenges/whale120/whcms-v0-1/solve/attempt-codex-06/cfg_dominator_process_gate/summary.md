# CFG Dominator Process Gate

- function_blocks: `242` reachable: `242`
- process_ok_block: `0x55b3`
- target_blocks: `{'process_flag_cmp': '0x49a9', 'process_role_cmp_setup': '0x49b4', 'process_user_cmp_setup': '0x49ce', 'not_allowed_send': '0x4b13', 'process_false_send': '0x5265', 'process_whale_string': '0x52ac', 'process_ok_format': '0x55b3', 'auth_success_flag_write': '0x5b03'}`

## Target Dominates Process OK
- `process_flag_cmp`: `True`
- `process_role_cmp_setup`: `True`
- `process_user_cmp_setup`: `True`
- `not_allowed_send`: `False`
- `process_false_send`: `False`
- `process_whale_string`: `True`
- `process_ok_format`: `True`
- `auth_success_flag_write`: `False`

## Process OK Dominator Tail
- `0x5063`
- `0x5074`
- `0x5082`
- `0x509a`
- `0x510b`
- `0x5118`
- `0x5142`
- `0x518c`
- `0x51ac`
- `0x51c4`
- `0x51e2`
- `0x51f9`
- `0x5208`
- `0x5218`
- `0x5223`
- `0x5234`
- `0x5279`
- `0x5294`
- `0x52ac`
- `0x55b3`

## Target Block First Ops
- `process_flag_cmp`
  - `0x49a9 cmp dword [rsp + 0x60], 0`
  - `0x49ae je 0x4b13`
- `process_role_cmp_setup`
  - `0x49b4 lea rdi, [rsp + 0x84]`
  - `0x49bc mov esi, 5`
  - `0x49c1 call fcn.000034b0`
  - `0x49c6 test eax, eax`
- `process_user_cmp_setup`
  - `0x49ce lea r12, [rsp + 0x64]`
  - `0x49d3 mov esi, 6`
  - `0x49d8 mov rdi, r12`
  - `0x49db call fcn.000034b0`
- `not_allowed_send`
  - `0x4b13 lea rsi, str._type_:_error___message_:_not_allowed_`
  - `0x4b1a mov edi, r15d`
  - `0x4b1d call fcn.00003ff0`
  - `0x4b22 jmp 0x4520`
- `process_false_send`
  - `0x5265 lea rsi, str._type_:_process___ok_:false`
  - `0x526c mov edi, r15d`
  - `0x526f call fcn.00003ff0`
  - `0x5274 jmp 0x4520`
- `process_whale_string`
  - `0x52ac mov rsi, qword [rsp]`
  - `0x52b0 lea rdi, str.whale`
  - `0x52b7 call fcn.00003ee0`
  - `0x52bc test eax, eax`
- `process_ok_format`
  - `0x55b3 push rax`
  - `0x55b4 mov ecx, 0xc0`
  - `0x55b9 mov edx, 1`
  - `0x55be mov r9d, ebx`
- `auth_success_flag_write`
  - `0x5b03 lea rdi, [rsp + 0x64]`
  - `0x5b08 mov rcx, rbp`
  - `0x5b0b mov esi, 0x20`
  - `0x5b10 xor eax, eax`
