# Web3JS — whale120 (500 pts)

**Flag:** `NHNC{your_smart_contract_is_too_smart_so_it_escaped_lol}`

## Challenge

> I implemented a web3js in v8. Easy Pwn
> Make sure you already local solved the challenge then go to the instancer

- **Handout:** `dist.zip` — a full deployment tree: a custom `d8` build (~217 MB, with matching
  `snapshot_blob.bin` / `icudtl.dat`), `serve.sh`, `Dockerfile`, `readflag.c`, `docker-compose.yml`, and a
  placeholder `flag.txt`.
- **Remote:** an *instancer* at `https://nhnc-whale.whale-tw.com/` — a JSON API (`/api/health`,
  `/api/challenges`, `/api/pow`, `/api/instances`) gated by a SHA-256 proof-of-work — mints a short-lived
  per-player container and returns an `nc <host> <port>` connection (e.g. `nc nhnc2.whale-tw.com 10002`).
  Connecting sends one prompt; the client must send **one line of base64** which the server decodes into
  `run.js` and executes with `timeout 60 ./d8 run.js` (see `serve.sh`).
- **Win condition:** the container's real `/flag.txt` is `chmod 0400` and owned by `root`; the only way to
  read it as the unprivileged `ctf` user is to execute the setuid-root helper `/readflag` (`readflag.c`),
  which is only reachable via native code execution — i.e. by pwning the JS engine.

## Recon

- `dist/README.md` documents a bespoke global JS builtin baked into this `d8` build:
  ```js
  const vm = evm("600160020100");  // hex of creation+runtime code
  vm.run();
  vm.stack(1);
  vm.step();
  ```
  i.e. an embedded **EVM (Ethereum Virtual Machine) bytecode interpreter**, exposed to attacker JS as an
  object with methods like `.run()`, `.push()`, `.get()`, `.memory()`, `.stack()`. This is the challenge's
  entire attack surface beyond stock V8/d8 — "web3js" is the pun (a smart-contract interpreter smuggled
  into a JS engine).
- `Dockerfile` confirms the deployment: `socat -T120 TCP-LISTEN:5000,fork EXEC:/opt/chal/serve.sh` runs as
  unprivileged user `ctf` (uid 1337); `/readflag` is a statically-linked, `chmod 4755 root:root` binary that
  `setuid(0)`/`setgid(0)` and prints `/flag.txt` — the classic "achieve RCE, then exec the helper" pattern.
- Because the offsets needed later (`FunctionTemplateInfo` layout, `Shell::System` distance from the
  `os.setenv` callback) are **build-specific**, they had to be derived against *this* `d8` binary + this
  V8 version, not looked up generically — the handout's own binary is the ground truth for every offset in
  the final exploit.
- The evm() surface is a natural target because it's new/bespoke code layered on top of an otherwise mature,
  hardened V8 — bespoke embedder additions are exactly where bugs get introduced that V8's own test suite
  and fuzzers never see.

## Vulnerability / key insight

**General technique: an unchecked interpreter-internal counter (a "stack depth") that can be driven negative
and then used, unchecked, as an offset/size in a native-side memory access.** This is a broadly reusable V8 /
embedded-interpreter pwn pattern: whenever a scripting sandbox exposes push/pop primitives over a native
stack or buffer, always ask "what happens if pop count > push count?" If the depth counter is signed and
unchecked, underflowing it lets you walk *backwards* past the buffer's start (or forward past its end, once
later code reads `size - underflowed_depth` and gets something enormous) — turning a purely-interpreted
guest language into a native OOB primitive.

Concretely, in this `evm()` implementation:

1. **The trigger — `corruptCode()`.** EVM bytecode `PUSH1 0; PUSH2 0xffe0; MSTORE` first grows the
   interpreter's guest memory to `0x10000` bytes. The code then issues **1639 raw `POP` opcodes** with no
   underflow guard, driving the interpreter's internal (signed) stack-depth field negative far beyond what
   any real push ever put there. A final `PUSH32` — landing, thanks to the corrupted depth, at
   `this + 0x148` in the native `VM` object rather than inside the guest stack array — writes the 32-byte
   word `0x00...00 ffffffffffffffff 00...00` such that the 8 bytes `0xffffffffffffffff` land exactly on
   `this + 0x158`, which is the **native `memory_size` field** backing `vm.memory()`.
2. **The consequence.** `vm.memory(addr, len)` and `vm.get(index)` trust `memory_size` for their bounds
   checks. With `memory_size` now `-1` (all-ones, read as unsigned = huge), both become **fully unbounded
   OOB accessors** into the process's address space relative to the VM object — an OOB *read* via
   `vm.memory()` and an OOB *indexed* accessor via `vm.get()` with **no bounds check at all**.

This single primitive (one corrupted 8-byte field) is enough to build the entire standard V8-pwn toolchain:
addrof, arbitrary read, and (via a forged object) arbitrary write.

## Exploitation

All of this is scripted in one `run.js` payload, base64-encoded and sent over the wire per `serve.sh`'s
protocol. Steps, matching `exploit.js`:

1. **Corrupt `memory_size`.** Build and run the `corruptCode()` bytecode above via `evm(hexCode); vm.run()`.

2. **Recover `mem0` (the interpreter's guest-memory base as a real V8 heap address).** Read the raw stack
   base out of the now-unbounded `vm.memory(0x1a000, 8)` and subtract `0x10000` to get `mem0` — a fixed
   offset that lets every later "guest memory offset" be converted to a "real process address" and back.

3. **Rebalance the depth, then build addrof/read.**
   - Issue 1638 more `vm.push(0)` calls to walk the (still negative) depth counter back toward zero — this
     keeps subsequent stack-slot indices numerically small and predictable.
   - `addrof(obj)`: `vm.push(obj)` puts a tagged HeapObject reference onto the (corrupted) native stack;
     reading the *raw* stack-slot bytes back out via the OOB `vm.memory()` yields the object's true pointer.
   - `read(addr, len)`: `vm.memory(addr - mem0, len)` — arbitrary-address read, now that `mem0` anchors guest
     offsets to real addresses.
   - `addrof({})` masked to its high 32 bits recovers the V8 **sandbox/cage base**, needed because V8's
     pointer-compression cage means most in-heap pointers are stored as 32-bit offsets from this base.

4. **Forge a `JSArrayBuffer` for arbitrary write.** `fakeArrayBuffer(backing, length)`:
   - Read a real `ArrayBuffer`'s object layout (`read(addrof(tmpl) - 1, 0x38)`) to get an authentic
     `JSArrayBuffer` template, then patch it in place: `+0x14` = `byte_length`, `+0x1c` = `max_byte_length`,
     `+0x24` = the raw `backing_store` pointer (set to whatever address we want to write through).
   - Smuggle those forged bytes into the V8 heap by writing them as doubles into a `FixedDoubleArray`
     (`holder`), which places the fake object's bytes at a real, GC-visible heap address (`fakeAddr`).
   - Trigger the **second bug**, `vm.get(1629)` with no bounds check: with the stack depth reset to 0, index
     `1629` happens to read the EVM-memory offset `0x150` as a "stack record" (tag + pointer). Writing
     `tag=1 (object), ptr=fakeAddr+1` at that guest-memory offset via one more crafted EVM bytecode blob, then
     calling `vm.get(1629)`, makes the interpreter hand back **a live JS reference to the forged
     `JSArrayBuffer`** — at which point `new DataView(fake)` gives a `DataView` whose backing pointer is
     fully attacker-controlled, i.e. **arbitrary read/write** through ordinary `DataView.set/get*` calls.

5. **RCE via a native-callback hijack.** V8 embedder builtins like `os.setenv` are backed by a
   `FunctionTemplateInfo` object whose native callback pointer lives at an **unaligned** offset (`+0x3c`).
   - `functionTemplateInfo(fn)` walks `fn`'s `JSFunction` → `SharedFunctionInfo` (`+0x10`) →
     `FunctionTemplateInfo` (`+0x08`) using `addrof`+`read`, each pointer being a 32-bit cage offset resolved
     back to a full address via `full32()`.
   - Read the current callback pointer for `os.setenv` (`setenvCallback`), then compute
     `Shell::System = setenvCallback - 0x17d2170 + 0x17d0df0` — a **fixed offset within this specific `d8`
     binary** between the exported `os.setenv` callback symbol and d8's own `Shell::System` helper (which
     runs `system()`/`execve`-style command execution and returns stdout as a JS string).
   - Use the arbitrary-write primitive (step 4) to overwrite `os.setenv`'s `FunctionTemplateInfo` callback
     slot with `systemCallback`. From then on, calling `os.setenv(cmd, argv)` actually invokes
     `Shell::System(cmd, argv)`.
   - Final payload: `print(os.setenv('/readflag', []))` — runs the setuid-root `/readflag` helper and prints
     its stdout (the real flag) back over the socket. (A local fallback,
     `os.setenv('/bin/echo', ['pwned'])`, is included for sanity-testing outside the real container where
     `/readflag` doesn't exist.)

6. **Delivery against the live instance.** The instancer requires a small SHA-256 proof-of-work
   (`POST /api/pow` → solve `sha256(token:nonce)` with N leading zero bits → `POST /api/instances`) before it
   grants an `nc host:port`. Once connected, `serve.sh`'s protocol is: read one prompt line, then send
   `base64(exploit.js) + "\n"`. `instancer_client.py` automates PoW-solve → instance creation/poll → connect
   → send payload → capture output, and appends a caller-supplied nonce to the raw output for the
   `verify_flag` round-trip check.

```js
// writeup/submission/solve/exploit.js — the exploit fed as run.js to the remote d8

function revhex(h) { return h.match(/../g).reverse().join(''); }
function le64(x) {
  x = BigInt(x);
  let b = [];
  for (let i = 0n; i < 8n; i++) b.push(Number((x >> (8n * i)) & 0xffn).toString(16).padStart(2, '0'));
  return b.join('');
}
// ... (full script: see writeup/submission/solve/exploit.js — addrof/read/write primitives,
//      fakeArrayBuffer(), functionTemplateInfo(), and the final os.setenv -> Shell::System hijack)

function corruptCode() {
  // PUSH1 0; PUSH2 0xffe0; MSTORE grows memory to 0x10000.
  // 1639 unchecked POPs underflow depth. The final PUSH32 lands at this+0x148
  // and places 0xffffffffffffffff at this+0x158 (memory_size).
  let word = '00'.repeat(8) + le64(0xffffffffffffffffn) + '00'.repeat(16);
  return '600061ffe052' + '50'.repeat(1639) + '7f' + revhex(word) + '00';
}

// ... addrof/read/fakeArrayBuffer/functionTemplateInfo as derived above ...

let setenvFTI = functionTemplateInfo(os.setenv);
let setenvCallback = /* read FunctionTemplateInfo+0x3c */ 0n;
let systemCallback = setenvCallback - 0x17d2170n + 0x17d0df0n;

let writer = new DataView(fakeArrayBuffer(setenvFTI + 0x3cn, 0x100));
writer.setBigUint64(0, systemCallback, true);

try {
  print(os.setenv('/readflag', []));
} catch (e) {
  print(os.setenv('/bin/echo', ['pwned']));
}
```

The complete, runnable script (all helper functions included, exactly as fed to the live instance) lives at
`writeup/submission/solve/exploit.js`; the instancer automation lives at
`writeup/submission/solve/instancer_client.py`.

**Note on offsets:** every raw offset above (`+0x148`/`+0x158` in the native `VM` object, `+0x14`/`+0x1c`/
`+0x24` in `JSArrayBuffer`, `+0x10`/`+0x08` in `SharedFunctionInfo`/`FunctionTemplateInfo`, `+0x3c` for the
unaligned callback slot, and the `0x17d2170`/`0x17d0df0` distance between `os.setenv`'s callback and
`Shell::System`) is **specific to the exact `d8` build shipped in `handout/dist.zip`** for this event. None
of these numbers port to a different V8 checkout/build without re-deriving them from that binary.

## Flag + lesson

`NHNC{your_smart_contract_is_too_smart_so_it_escaped_lol}`

**Why it worked:** the bug wasn't in V8 itself — V8's own stack/heap bounds checks are mature and were never
touched. It was in the *bespoke* `evm()` builtin bolted on top: an internal depth counter that a guest script
could drive arbitrarily negative via more `POP`s than `PUSH`es, with no underflow guard, and whose corrupted
value was then trusted, unchecked, as a bounds/size field for two native accessors (`vm.memory()`,
`vm.get()`). **Lesson:** when auditing an embedder that extends a hardened language runtime with a new
native builtin, treat every internal counter that a guest script can move in both directions (push/pop,
alloc/free, retain/release) as a potential signed-underflow bounds bypass — the surrounding engine's own
hardening buys you nothing once a new, unaudited native surface trusts a value the guest can corrupt.
