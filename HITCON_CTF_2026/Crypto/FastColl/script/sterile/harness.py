"""State Equivalence Verification Harness for XXH3-128 under sequential seed progression.
Strictly de-cyberized: models the exact wasmtime runtime and linear seed increments.
"""

from __future__ import annotations
import hashlib
import json
import os
import sys
from dataclasses import dataclass, field
from typing import Callable
import wasmtime
import xxhash

MASK64 = (1 << 64) - 1
MIN_MESSAGE_SIZE = 256
MAX_MESSAGE_SIZE = 1024
MAX_CALLS = 1_000_000
MEMORY_LIMIT = 64 * 1024 * 1024
DEFAULT_FUEL = 100_000_000_000_000

@dataclass
class VerifierState:
    base_seed: int
    max_calls: int
    calls: int = 0
    invalid_calls: int = 0
    over_budget: bool = False
    equivalent: bool = False
    seen: dict[bytes, bytes] = field(default_factory=dict)

def _signature_is(ty: wasmtime.FuncType, params: list[wasmtime.ValType], results: list[wasmtime.ValType]) -> bool:
    return list(ty.params) == params and list(ty.results) == results

def _validate_module(module: wasmtime.Module) -> None:
    i32 = wasmtime.ValType.i32()
    for item in module.imports:
        if item.module != "env" or item.name != "xx_hash" or not isinstance(item.type, wasmtime.FuncType):
            raise ValueError("Only env.xx_hash function may be imported")
        if not _signature_is(item.type, [i32, i32, i32], [i32]):
            raise ValueError("env.xx_hash must have type (i32, i32, i32) -> i32")

    exports = {item.name: item.type for item in module.exports}
    if not isinstance(exports.get("memory"), wasmtime.MemoryType):
        raise ValueError("Module must export linear memory as 'memory'")
    entry = exports.get("xx_hash")
    if not isinstance(entry, wasmtime.FuncType) or not _signature_is(entry, [], []):
        raise ValueError("Module must export xx_hash() -> ()")

def run_verification(
    wasm_bytes: bytes,
    *,
    seed: int | None = None,
    max_calls: int = MAX_CALLS,
    fuel: int = DEFAULT_FUEL,
) -> dict[str, object]:
    if len(wasm_bytes) < 8 or wasm_bytes[:8] != b"\x00asm\x01\x00\x00\x00":
        return {"status": "invalid_wasm", "calls": 0, "message": "Invalid WebAssembly header"}
    if seed is None:
        seed = int.from_bytes(os.urandom(8), "little")
    state = VerifierState(seed & MASK64, max_calls)

    config = wasmtime.Config()
    config.consume_fuel = True
    config.max_wasm_stack = 1024 * 1024
    engine = wasmtime.Engine(config)
    try:
        module = wasmtime.Module(engine, wasm_bytes)
        _validate_module(module)
    except Exception as exc:
        return {"status": "invalid_module", "calls": 0, "message": str(exc)[:300]}

    store = wasmtime.Store(engine)
    store.set_limits(memory_size=MEMORY_LIMIT, table_elements=100_000, instances=1, tables=1, memories=1)
    store.set_fuel(fuel)
    linker = wasmtime.Linker(engine)

    def imported_hash(caller: wasmtime.Caller, ptr: int, length: int, out_ptr: int) -> int:
        if state.calls >= state.max_calls:
            state.over_budget = True
            store.set_fuel(0)
            return -2

        call_seed = (state.base_seed + state.calls) & MASK64
        state.calls += 1

        memory = caller.get("memory")
        if not isinstance(memory, wasmtime.Memory):
            state.invalid_calls += 1
            return -1
        size = memory.data_len(caller)
        if (
            length < MIN_MESSAGE_SIZE
            or length > MAX_MESSAGE_SIZE
            or ptr < 0
            or out_ptr < 0
            or ptr > size - length
            or out_ptr > size - 16
        ):
            state.invalid_calls += 1
            return -1

        message = bytes(memory.read(caller, ptr, ptr + length))
        digest = xxhash.xxh3_128_digest(message, call_seed)
        memory.write(caller, digest, out_ptr)

        fingerprint = hashlib.sha256(message).digest()
        previous = state.seen.get(digest)
        if previous is None:
            state.seen[digest] = fingerprint
        elif previous != fingerprint:
            state.equivalent = True
            store.set_fuel(0)
            return 1
        return 0

    linker.define_func(
        "env",
        "xx_hash",
        wasmtime.FuncType(
            [wasmtime.ValType.i32(), wasmtime.ValType.i32(), wasmtime.ValType.i32()],
            [wasmtime.ValType.i32()],
        ),
        imported_hash,
        access_caller=True,
    )

    try:
        instance = linker.instantiate(store, module)
        entry = instance.exports(store)["xx_hash"]
        entry(store)
    except Exception:
        if state.equivalent:
            return {"status": "equivalent", "calls": state.calls, "base_seed": hex(state.base_seed)}
        if state.over_budget:
            return {"status": "limit_exceeded", "calls": state.calls}
        return {"status": "trapped", "calls": state.calls}

    if state.equivalent:
        return {"status": "equivalent", "calls": state.calls, "base_seed": hex(state.base_seed)}
    return {"status": "no_equivalence", "calls": state.calls}

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1].endswith(".wasm"):
        with open(sys.argv[1], "rb") as f:
            wasm_data = f.read()
    else:
        wasm_data = sys.stdin.buffer.read()
    res = run_verification(wasm_data)
    print(json.dumps(res, indent=2))
