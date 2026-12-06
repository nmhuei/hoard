import sys, time
base="/Users/jeromequeck/CTF/competitions/boroctf/challenges/Rev/omegacode/solve/attempt-claude-06"
sys.path.insert(0, base)
from asm import Asm
from oc import compile_run, gauntlet_submit

def build(header=True, blank=True):
    a = Asm()
    a.declare("s", "str", " | ")
    a.declare("h", "str", "===YOUR CODE===:")
    a.declare("e", "str", "EOF")
    a.declare("o","int",1); a.declare("w","int",16); a.declare("n","int",0)
    a.declare("u","int",16); a.declare("t","int",16); a.declare("m","int",16)
    for v in ["i","j","k","a","b","c","d","f","g","l","r"]:
        a.declare(v, "jmp", None)
    a.emit_declarations()
    a.di("o"); a.di("o"); a.op("ma"); a.store("n")
    if header:
        a.di("h"); a.fo()
        if blank: a.di("z"); a.fo()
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

def submit(name, **cfg):
    P=build(**cfg)
    intro,out=gauntlet_submit(P, wait=60)
    txt=out.decode(errors="replace")
    v="PASS-FLAG" if "boroctf{" in txt.lower() else ("SORRY" if "sorry" in txt.lower() else "UNK")
    print(name, "->", v)
    if v=="PASS-FLAG": print(txt)
    return v

if __name__=="__main__":
    submit("noheader", header=False)
    time.sleep(1)
    submit("header_noblank", header=True, blank=False)
