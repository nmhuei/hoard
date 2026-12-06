## CCVM1 ISA Clarification

### Blob Layout

```text
magic:        "CCVM1"
u16le:        constants_len
u16le:        bytecode_len
bytes:        constants
bytes:        bytecode
```

For this challenge:

```text
constants_len = 64
bytecode_len  = 225
```

### VM State

- Registers `r0..r7` are `uint32`
- Memory is `256` bytes
- Constants are `16` little-endian `uint32` values
- All arithmetic wraps to 32 bits
- `HALT` returns `memory[:32]`

### Opcodes

```text
0x01 reg imm32       reg = imm32
0x02 reg offset      reg = u32(input[offset:offset+4])
0x03 reg index       reg = u32(constants[index*4:index*4+4])
0x04 dst src         dst = dst ^ src
0x05 dst src         dst = dst + src
0x06 reg amount      reg = rol32(reg, amount)
0x07 dst src         dst = dst * src
0x08 offset reg      memory[offset:offset+4] = reg as little-endian u32
0x09 reg offset      reg = u32(memory[offset:offset+4])
0x0a dst a b         dst = (a ^ rol32(b, 9)) + 0x9e3779b9
0x0b reg rel8        if reg != 0: ip += rel8
0xff                 halt, return memory[:32]
```

The proof is the 32 raw bytes returned by the VM, then base64url encoded without padding.

---

## Token / Proof Protocol Clarification

Use `/api/info` and the leaked component from the same active instance.

### Instance Metadata

From `/api/info`:

```python
team_id = info["team"]
server_time = int(info["server_time"])
```

### Nonce

```python
nonce = sha256(f"{team_id}:{server_time}".encode()).digest()[:16]
```

### Base64url

```python
base64.urlsafe_b64encode(data).rstrip(b"=").decode()
```

### Core Payload

```json
{
  "uid": "admin",
  "team": "team_id",
  "exp": "server_time + 900",
  "nonce": "base64url(nonce)"
}
```

In Python form:

```python
core_payload = {
    "uid": "admin",
    "team": team_id,
    "exp": server_time + 900,
    "nonce": base64url(nonce),
}
```

### Canonical JSON

```python
json.dumps(obj, separators=(",", ":"), sort_keys=True).encode()
```

### VM Input Material

```python
canonical = canonical_json(core_payload)
input_material = (
    sha256(canonical).digest()
    + nonce
    + sha256(nonce + canonical + constants[:16]).digest()
)
```

Then:

```python
proof = run_ccvm1(bytecode, constants, input_material)
```

### Final Token Payload

```python
final_token_payload = {
    "uid": "admin",
    "team": team_id,
    "exp": server_time + 900,
    "nonce": base64url(nonce),
    "proof": base64url(proof),
}
```

### Token

```python
token = base64url(canonical_json(final_token_payload))
```

### Final Request

```http
GET /admin/flag
Authorization: Bearer <token>
```