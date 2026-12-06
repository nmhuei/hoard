import sys, time
base="/Users/jeromequeck/CTF/competitions/boroctf/challenges/Rev/omegacode/solve/attempt-claude-06"
sys.path.insert(0, base)
from asm import Asm
from build import str_literal
from oc import compile_run, gauntlet_submit

def build(header=True, blankline=True, skip_blank=False):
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
    for v in ["i","j","k","a","b","c","d","f","g","p","q","l","r"]:
        a.declare(v, "jmp", None)
    a.emit_declarations()
    a.di("o"); a.di("o"); a.op("ma"); a.store("n")   # n=2
    if header:
        a.di("h"); a.fo()
        if blankline:
            a.di("z"); a.fo()      # undefined single-letter z -> "" -> "\n"
    a.label("LOOP")
    a.fi(); a.store("v")
    a.di("v"); a.di("e"); a.op("eq")
    a.cjump("a","b","NOTEOF","ISEOF")
    a.label("NOTEOF")
    if skip_blank:
        # if v == "" skip (compare to undefined y -> empty). reuse spare vars? need a cjump pair.
        # We'll detect blank via sl(v)==0  -> but need a 'zero' computed. Use: di v; sl -> len; if len==0 skip.
        # Simpler: compare v to empty string (di of undefined 'x'): eq -> flag; cjump to SKIP/CONT
        a.di("v"); a.di("x"); a.op("eq")
        a.cjump("p","q","CONT","SKIP")   # flag=1(blank)->SKIP(higher)
        a.label("CONT")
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
    a.cjump("p2" if False else "p","q","HAS_TENS","ONLY_U") if False else None
    # NOTE: p,q reused -> conflict if skip_blank. Disable skip_blank+tens combo for >9? we only need <=9 so tens never triggers.
    a.cjump("l","r","HAS_TENS","ONLY_U")  # reuse l,r (tens-carry path) since inputs<=9 -> no carry anyway
    a.label("HAS_TENS")
    a.di("t"); a.fr(); a.di("u"); a.fr()
    a.jump("i","SEP")
    a.label("ONLY_U")
    a.di("u"); a.fr()
    a.label("SEP")
    a.di("s"); a.fr()
    a.di("v"); a.fo()
    a.op("dp")
    if skip_blank:
        a.label("SKIP")
        a.jump("j","LOOP")
    else:
        a.jump("j","LOOP")
    # carry path (won't trigger for <=9 inputs but must exist/valid)
    a.label("CARRY")
    a.di("w"); a.store("u")
    a.di("t"); a.di("o"); a.op("ma"); a.store("t")
    a.jump("k","PRINT")
    a.label("ISEOF")
    a.ex()
    return a.resolve()

def reference(lines, header=True, blankline=True, skip_blank=False):
    out=""
    if header:
        out+="===YOUR CODE===:\n"
        if blankline: out+="\n"
    n=0
    for L in lines:
        v=L  # RAW (no strip)
        if skip_blank and v=="":
            continue
        n+=1; out+="%d | %s\n"%(n,v)
    return out

def myout(P, stdin):
    out=compile_run(P, stdin, wait=15).decode(errors="replace")
    # program output begins after the code-echo. Find the SECOND code-echo region OR after our header.
    # Strategy: the code-echo lists 'zz' lines; our program output won't contain 'zz '. Take substring after last 'zz' line? fragile.
    # Better: echo ends with the final source line; our source ends with 'ex'. Find '| ex\n' then take the rest.
    idx=out.rfind("| ex\n")
    return out[idx+5:] if idx>=0 else "NOEX:"+repr(out[-160:])

VAR = sys.argv[1] if len(sys.argv)>1 else "validate"
configs = {
 "V1": dict(header=True, blankline=True, skip_blank=False),
 "V2": dict(header=False,blankline=False,skip_blank=False),
 "V3": dict(header=True, blankline=False,skip_blank=False),
 "V4": dict(header=True, blankline=True, skip_blank=True),
}

if VAR=="validate":
    for name,cfg in configs.items():
        try:
            P=build(**cfg)
        except Exception as e:
            print(name,"BUILD ERR",e); continue
        tc=["alpha","beta","gamma"]
        stdin=("\n".join(tc)+"\nEOF\n").encode()
        mo=myout(P,stdin); ref=reference(tc,**cfg)
        ok=mo==ref
        print(name,"clean MATCH=",ok)
        if not ok:
            print("  mine=",repr(mo[:140])); print("  ref =",repr(ref[:140]))
        time.sleep(0.3)
else:
    cfg=configs[VAR]
    P=build(**cfg)
    open("/Users/jeromequeck/.claude/jobs/4ca1a33c/tmp/%s.oc"%VAR,"w").write("\n".join(P)+"\n")
    intro,out=gauntlet_submit(P, wait=60)
    txt=out.decode(errors="replace")
    verdict="PASS-FLAG" if "boroctf{" in txt.lower() else ("SORRY" if "sorry" in txt.lower() else "UNKNOWN")
    print(VAR, "GAUNTLET:", verdict)
    print(repr(txt[-300:]))
