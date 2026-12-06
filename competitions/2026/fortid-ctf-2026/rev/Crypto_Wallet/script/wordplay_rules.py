#!/usr/bin/env python3
"""Enumerate IATA-acrostic candidates near the four airports.

LAX has no exact third-letter X in the WhatFreeWords wordlist.
This script explores alternative X encodings using a final x suffix or "ex".
"""
import sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE/"whatfreewords-py"))
sys.path.insert(0,str(HERE.parent/"solver"))
from whatfreewords import WhatFreeWords
from acrostic_rules import all_near
from generate_pools import AIRPORTS
from solve import WORD_INDEX

w=WhatFreeWords()
print("Words starting with x in 40k list:",sum(z.startswith("x") for z in w.num2word),flush=True)
pools={}
for code,center in AIRPORTS:
    full=all_near(center)
    if code!="lax":
        chosen=sorted(((dist,word) for word,dist in full.items() if "".join(x[0] for x in word)==code))
        pools[code]=chosen
        print(code.upper(),"acrostic",len(chosen),"strict-BIP39",sum(all(v in WORD_INDEX for v in t) for _,t in chosen),flush=True)
    else:
        opts={
          "x_end":lambda t:t[0].startswith("l") and t[1].startswith("a") and t[2].endswith("x"),
          "ex_prefix":lambda t:t[0].startswith("l") and t[1].startswith("a") and t[2].startswith("ex"),
          "x_any":lambda t:t[0].startswith("l") and t[1].startswith("a") and "x" in t[2],
          "initial_la":lambda t:t[0].startswith("l") and t[1].startswith("a"),
          "any_x":lambda t:"x" in "".join(t)
        }
        for tag,fn in opts.items():
            chosen=sorted(((dist,word) for word,dist in full.items() if fn(word)))
            pools[tag]=chosen
            print("LAX",tag,len(chosen),"strict-BIP39",sum(all(v in WORD_INDEX for v in t) for _,t in chosen),flush=True)
            print("  nearest:",[(round(d,1),".".join(t)) for d,t in chosen[:12]],flush=True)
for name,chosen in pools.items():
    (HERE/f"wordplay_{name}.txt").write_text("\n".join(".".join(t) for _,t in chosen)+"\n")
