#!/usr/bin/env python3
"""
spidr SOLVER  (Grey Cat 2026, rev)

main():
    printf(">> ")
    scanf("%llu", &x)             # x at [rbp-0x18]
    orig = x                       # saved at [rbp-0x10]
    tjlfs(&x)                      # mutate x in place
    if x == 0x67696d65666c6167:    # bytes "gimeflag" BE
        printf("grey{%llu}\n", orig)
    else: puts("...")

Each _Z5xxxxxPy(unsigned long long*) is a little state-machine VM:
  state := START (from prologue 'mov dword[rbp-0x4], 0xSTART')
  loop:
    if state == Ci:
        state := Ni
        *x = OP(const_i, *x)       # OP in {imul, add, xor, sub} ; rdx=const, rax=*x
        goto loop
    ...
    if state == terminal:
        call _Z5next(&x)           # chain to next function (or bare return = end)
        return

So the whole transform is the ordered concatenation of every op encountered
while following the state chain inside each function, then chasing the
terminal 'call _Z5next' to the next function, starting at tjlfs.

All ops are u64 bijections => unique preimage of the target => unique flag.
"""
import re, os, subprocess

HERE   = os.path.dirname(os.path.abspath(__file__))
CHAL   = os.path.join(HERE, "..", "handout", "chal")
DISASM = "/tmp/spidr_disasm.txt"
M      = (1 << 64) - 1
TARGET = 0x67696d65666c6167
ENTRY  = "_Z5tjlfsPy"

# ---------------------------------------------------------------- disassemble
if not os.path.exists(DISASM) or os.path.getsize(DISASM) == 0:
    out = subprocess.check_output(
        ["objdump", "-d", "--no-show-raw-insn", "-M", "intel", CHAL]
    ).decode()
    open(DISASM, "w").write(out)
LINES = open(DISASM).read().splitlines()

def strip(ln): return re.sub(r'^\s*[0-9a-f]+:\s*', '', ln).strip()

funcs = {}
cur = None
for ln in LINES:
    m = re.match(r'^[0-9a-f]+ <([^>]+)>:', ln)
    if m:
        cur = m.group(1); funcs[cur] = []
    elif cur is not None and re.match(r'^\s*[0-9a-f]+:', ln):
        funcs[cur].append(strip(ln))

# ---------------------------------------------------------------- parse one func
def parse_func(name):
    ins = funcs[name]
    start = None
    for i in ins:
        m = re.match(r'mov\s+dword ptr \[rbp - 0x4\], (0x[0-9a-f]+)$', i)
        if m: start = int(m.group(1), 16); break
    trans = {}
    term_call = None
    i = 0; n = len(ins)
    while i < n:
        m = re.match(r'cmp\s+dword ptr \[rbp - 0x4\], (0x[0-9a-f]+)$', ins[i])
        if not m:
            i += 1; continue
        st = int(m.group(1), 16)
        nxt = const = op = None; call = None; je_exit = False
        j = i + 1
        while j < n and not re.match(r'cmp\s+dword ptr \[rbp - 0x4\],', ins[j]):
            if re.match(r'je\s+', ins[j]): je_exit = True
            mm = re.match(r'mov\s+dword ptr \[rbp - 0x4\], (0x[0-9a-f]+)$', ins[j])
            if mm and nxt is None: nxt = int(mm.group(1), 16)
            mc = re.match(r'movabs\s+rdx, (-?0x[0-9a-f]+)$', ins[j])
            if mc: const = int(mc.group(1), 16) & M
            mo = re.match(r'(imul|add|xor|sub)\s+rdx, rax$', ins[j])
            if mo: op = mo.group(1)
            if re.search(r'\b(rol|ror|shl|shr|sar|not|neg|sbb|adc)\b', ins[j]):
                raise SystemExit(f"UNHANDLED op in {name}: {ins[j]!r}")
            if re.match(r'(imul|add|xor|sub)\s+rax, rdx$', ins[j]):
                raise SystemExit(f"REVERSED operand order in {name}: {ins[j]!r}")
            mcl = re.match(r'call\s+(?:0x)?[0-9a-f]+ <([^>]+)>$', ins[j])
            if mcl: call = mcl.group(1)
            j += 1
        if call is not None:
            term_call = call
        elif je_exit and op is None and const is None and nxt is None:
            # terminal exit dispatch: 'cmp state,TERMINAL ; je <ret>'  -> end of chain
            pass
        else:
            if op is None or const is None or nxt is None:
                raise SystemExit(f"BAD block {name} state={hex(st)}: op={op} const={const} nxt={nxt}")
            trans[st] = (op, const, nxt)
        i = j
    return start, trans, term_call

def func_ops(name):
    start, trans, term_call = parse_func(name)
    ops = []
    s = start
    steps = 0
    while s in trans:
        op, c, nxt = trans[s]
        ops.append((op, c))
        s = nxt
        steps += 1
        if steps > 100000:
            raise SystemExit(f"state loop runaway in {name}")
    return ops, term_call

GLOBAL = []
visited = []
fn = ENTRY
steps = 0
while fn is not None:
    ops, nxt = func_ops(fn)
    visited.append((fn, len(ops), nxt))
    GLOBAL.extend(ops)
    fn = nxt
    steps += 1
    if steps > 10000:
        raise SystemExit("function chain runaway")

print(f"[+] functions in chain: {len(visited)}")
print(f"[+] total ops: {len(GLOBAL)}")
hist = {}
for op, c in GLOBAL: hist[op] = hist.get(op, 0) + 1
print(f"[+] op histogram: {hist}")

# ---------------------------------------------------------------- forward & inverse
def apply_op(x, op, c):
    if op == 'imul': return (x * c) & M
    if op == 'add':  return (x + c) & M
    if op == 'sub':  return (c - x) & M          # rdx=c; sub rdx,rax => c - x
    if op == 'xor':  return x ^ c
    raise ValueError(op)

def forward(x):
    for op, c in GLOBAL:
        x = apply_op(x, op, c)
    return x

def inverse(y):
    for op, c in reversed(GLOBAL):
        if op == 'imul':
            assert c & 1, "even multiplier not invertible"
            y = (y * pow(c, -1, 1 << 64)) & M
        elif op == 'add':
            y = (y - c) & M
        elif op == 'sub':
            y = (c - y) & M
        elif op == 'xor':
            y = y ^ c
    return y

x = inverse(TARGET)
chk = forward(x)
print(f"[+] recovered x = {x}")
print(f"[+] sanity forward(x) = {hex(chk)}  target = {hex(TARGET)}  "
      f"{'(model self-consistent)' if chk == TARGET else 'MISMATCH!'}")
assert chk == TARGET

FLAG = f"grey{{{x}}}"
print(f"[+] FLAG = {FLAG}")
open(os.path.join(HERE, "FLAG.txt"), "w").write(FLAG + "\n")
open(os.path.join(HERE, "INPUT.txt"), "w").write(str(x) + "\n")
print(f"[+] wrote FLAG.txt and INPUT.txt (input number = {x})")
