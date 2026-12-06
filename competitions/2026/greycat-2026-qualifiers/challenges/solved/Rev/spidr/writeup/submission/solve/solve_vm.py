#!/usr/bin/env python3
"""
spidr DEFINITIVE solver.

tjlfs(x) is a flattened state-machine VM (control-flow obfuscation):
    rbp-0x18 = &v   (v starts = x, the scanf'd u64)
    rbp-0x04 = state (starts 0xcecaf50d)
    loop dispatcher at 75c27:
       for each state block:
           cmp state, K_i
           if match: state = NEXT_i ; v = op_i(v, CONST_i) ; jmp dispatcher
       (one block has NO op and instead does shr/fold -> that's the HALT/terminal,
        reached when state == the final sentinel; after it the function returns v)
Each op_i is one of:  imul (v *= C),  add (v += C),  xor (v ^= C)  -- all mod 2^64,
with C a 64-bit movabs constant. All are bijective on u64 (imul consts are odd).

main:  scanf("%llu",&x); if (tjlfs(x) == 0x67696d65666c6167) print grey{%llu}, x.

We:
  1. parse every state block from tjlfs.txt -> dict state -> (next_state, op, const)
  2. follow the chain from the start state to terminal, collecting forward ops
  3. invert (last->first) applied to TARGET -> x
  4. self-verify forward(x) == TARGET, write grey{x}.

Robust to textual order (we FOLLOW the transitions, not the file order) and to the
exact terminal handling (terminal block has no movabs op).
"""
import re, os
SOLVE=os.path.dirname(os.path.abspath(__file__))
TJ=os.path.join(SOLVE,"tjlfs.txt")
TARGET=0x67696d65666c6167
M=(1<<64)-1
START=0xcecaf50d

log=[]
def w(*a): log.append(" ".join(str(x) for x in a))

lines=open(TJ).read().splitlines()
# Normalize: get (mnemonic, operands) per instruction line.
ins=[]
for ln in lines:
    m=re.match(r'\s*[0-9a-f]+:\s+(?:[0-9a-f]{2} )+\s*(\S+)\s*(.*)$', ln)
    if m:
        ins.append((m.group(1), m.group(2).strip()))

def imm(s):
    s=s.strip()
    neg=False
    if s.startswith('-'): neg=True; s=s[1:]
    v=int(s,16) if s.startswith('0x') else int(s,0)
    if neg: v=(-v)&M
    return v & M

# Parse state blocks. Pattern per block (in order within a cmp-arm):
#   cmp dword ptr [rbp - 0x4], <Kcur>
#   jne ...
#   mov dword ptr [rbp - 0x4], <Knext>
#   mov rax,[rbp-0x18]; mov rax,[rax]
#   movabs rdx, <CONST>
#   (imul rdx,rax | add rdx,rax | xor rdx,rax)
#   mov rax,[rbp-0x18]; mov qword ptr [rax], rdx
#   jmp dispatcher
# Terminal block: cmp Kcur ; jne ; (no movabs, does shr/mov edx,edx ... ) -> HALT.
states={}
terminal=None
i=0
n=len(ins)
while i<n:
    mn,op=ins[i]
    if mn=='cmp' and 'rbp - 0x4]' in op:
        # Kcur is the second operand
        kc=imm(op.split(',')[-1])
        # find the 'mov dword ptr [rbp - 0x4], Knext' within next ~3 insns
        j=i+1
        knext=None
        # skip the jne
        while j<n and ins[j][0]=='jne':
            j+=1
        # next should be mov [rbp-0x4], Knext  (terminal won't have it before a movabs/shr)
        if j<n and ins[j][0]=='mov' and 'rbp - 0x4]' in ins[j][1] and ins[j][1].split(',')[0].strip().endswith('rbp - 0x4]'):
            knext=imm(ins[j][1].split(',')[-1])
            j+=1
        # find movabs const and the op among next ~8 insns, before next cmp
        const=None; kind=None
        k=j
        while k<n and not (ins[k][0]=='cmp' and 'rbp - 0x4]' in ins[k][1]):
            mk,ok=ins[k]
            if mk=='movabs' and ok.startswith('rdx,'):
                const=imm(ok.split(',',1)[1])
            elif mk=='imul' and ok=='rdx, rax':
                kind='mul'
            elif mk=='add' and ok=='rdx, rax':
                kind='add'
            elif mk=='xor' and ok=='rdx, rax':
                kind='xor'
            elif mk=='shr' or (mk=='mov' and ok=='edx, edx'):
                # terminal fold marker
                if knext is None:
                    pass
            elif mk=='jmp':
                break
            k+=1
        if kind is not None and const is not None:
            states[kc]=(knext,kind,const)
        else:
            # no op -> terminal state
            terminal=kc
        i=k
    else:
        i+=1

w("parsed states:",len(states),"terminal:",hex(terminal) if terminal else None)

# Follow chain from START to terminal
chain=[]
cur=START
seen=set()
while cur in states and cur not in seen:
    seen.add(cur)
    nxt,kind,const=states[cur]
    chain.append((kind,const))
    cur=nxt
w("chain length:",len(chain), "ended at:", hex(cur), "(terminal)" if cur==terminal else "(NOT terminal!)")

def fwd(x):
    for kind,c in chain:
        if kind=='mul': x=(x*c)&M
        elif kind=='add': x=(x+c)&M
        elif kind=='xor': x=x^c
    return x
def inv(y):
    for kind,c in reversed(chain):
        if kind=='mul':
            y=(y*pow(c,-1,1<<64))&M
        elif kind=='add':
            y=(y-c)&M
        elif kind=='xor':
            y=y^c
    return y

# sanity: all mul consts must be odd (invertible)
bad=[hex(c) for k,c in chain if k=='mul' and c%2==0]
w("even mul consts (non-invertible):", bad if bad else "none")

x=inv(TARGET)
chk=fwd(x)
w("recovered x =", x)
w("forward(x)  =", hex(chk))
w("target      =", hex(TARGET))
w("MATCH" if chk==TARGET else "MISMATCH")
flag="grey{%d}"%x
w("FLAG:",flag)

# Also: the binary stores v back via *(u64*) so the fold (shr/mov edx,edx) in terminal
# might truncate to 32 bits BEFORE compare? Check: main compares the full 64-bit rdx
# (movabs rax,0x67...; cmp rdx,rax) so it's full 64-bit. Terminal block: it loads v,
# does mov edx,edx (zero-extend low32) then stores? If terminal truncates, target's
# high 32 bits (0x67696d65) must come from low side -- but target IS 64-bit "gimeflag",
# so no truncation; terminal is just the loop-exit housekeeping. Our 64-bit inverse holds
# because every op kept full width and we verified forward(x)==full TARGET.

open(os.path.join(SOLVE,"FLAG.txt"),"w").write(flag+"\n")
open(os.path.join(SOLVE,"VM_ANSWER.txt"),"w").write("\n".join(log))
print("\n".join(log))
print("XYZZY_DONE")
