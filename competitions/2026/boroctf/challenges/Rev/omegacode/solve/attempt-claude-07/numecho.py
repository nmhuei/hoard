import sys, time
base="/Users/jeromequeck/CTF/competitions/boroctf/challenges/Rev/omegacode/solve/attempt-claude-06"
sys.path.insert(0, base)
from asm import Asm
from oc import compile_run, gauntlet_submit

def build(coerce_int=True):
    a = Asm()
    a.declare("s", "str", " | ")
    a.declare("h", "str", "===YOUR CODE===:")
    a.declare("e", "str", "EOF")
    a.declare("o", "int", 1)
    a.declare("w", "int", 16)
    a.declare("n", "int", 0)
    a.declare("u", "int", 16)
    a.declare("t", "int", 16)
    a.declare("m", "int", 16)
    a.declare("y", "int", 0)   # zero for coercion
    for v in ["i","j","k","a","b","c","d","f","g","l","r"]:
        a.declare(v, "jmp", None)
    a.emit_declarations()
    a.di("o"); a.di("o"); a.op("ma"); a.store("n")   # n=2
    a.di("h"); a.fo()
    a.di("z"); a.fo()      # blank line
    a.label("LOOP")
    a.fi(); a.store("v")
    a.di("v"); a.di("e"); a.op("eq")
    a.cjump("a","b","NOTEOF","ISEOF")
    a.label("NOTEOF")
    a.di("u"); a.di("o"); a.op("ma"); a.store("u")
    a.di("u"); a.op("sl"); a.di("n"); a.op("eq")
    a.cjump("c","d","PRINT","CARRY")
    a.label("PRINT")
    a.di("m"); a.di("w"); a.op("eq")
    a.cjump("f","g","HAS_HUND","CHK_TENS")
    a.label("HAS_HUND")
    a.di("m"); a.fr(); a.di("t"); a.fr(); a.di("u"); a.fr()
    a.jump("i","SEP")
    a.label("CHK_TENS")
    a.di("t"); a.di("w"); a.op("eq")
    a.cjump("l","r","HAS_TENS","ONLY_U")
    a.label("HAS_TENS")
    a.di("t"); a.fr(); a.di("u"); a.fr()
    a.jump("i","SEP")
    a.label("ONLY_U")
    a.di("u"); a.fr()
    a.label("SEP")
    a.di("s"); a.fr()
    if coerce_int:
        a.di("v"); a.di("y"); a.op("ma"); a.fo()   # print numval(v) -> strips leading spaces, digits round-trip
    else:
        a.di("v"); a.fo()
    a.op("dp")
    a.jump("j","LOOP")
    a.label("CARRY")
    a.di("w"); a.store("u")
    a.di("t"); a.di("o"); a.op("ma"); a.store("t")
    a.jump("k","PRINT")
    a.label("ISEOF")
    a.ex()
    return a.resolve()

def numval(strp):
    n=0
    for ch in strp:
        n=n*26+(ord(ch)-32)
    return max(n,0)
def b26(n):
    if n<=0: return [0]
    d=[]
    while n: d.append(n%26); n//=26
    return d[::-1]
def numprint(strp):
    return ''.join(chr(32+x) for x in b26(numval(strp)))

def reference(lines, coerce=True):
    out="===YOUR CODE===:\n\n"; n=0
    for L in lines:
        s=L.strip()
        if s=="": continue
        n+=1
        val = numprint(L) if coerce else L
        out+="%d | %s\n"%(n,val)
    return out

def myout(P, stdin):
    out=compile_run(P, stdin, wait=15).decode(errors="replace")
    idx=out.rfind("| ex\n")
    return out[idx+5:] if idx>=0 else "NOEX:"+repr(out[-160:])

mode = sys.argv[1] if len(sys.argv)>1 else "validate"
if mode=="validate":
    P=build(coerce_int=True)
    print("LINES",len(P))
    for tc in [[" 42"," 7","100"], ["1","22","333"], ["  5"]]:
        stdin=("\n".join(tc)+"\nEOF\n").encode()
        mo=myout(P,stdin); ref=reference(tc)
        print("tc",tc,"MATCH",mo==ref)
        if mo!=ref:
            print("  mine",repr(mo[:120])); print("  ref ",repr(ref[:120]))
        time.sleep(0.3)
else:
    P=build(coerce_int=True)
    open("/Users/jeromequeck/.claude/jobs/4ca1a33c/tmp/numecho.oc","w").write("\n".join(P)+"\n")
    intro,out=gauntlet_submit(P, wait=60)
    txt=out.decode(errors="replace")
    verdict="PASS-FLAG" if "boroctf{" in txt.lower() else ("SORRY" if "sorry" in txt.lower() else "UNKNOWN")
    print("numecho GAUNTLET:", verdict)
    print(repr(txt[-400:]))
