#!/usr/bin/env python3
"""
VECTOR D — final solver for "Training Shooting Flags".

End-to-end structural recovery of the 25-byte flag from the ECP5 bitstream, using the
prjtrellis ecp_vlog.py-recovered structural netlists (work/calib_recovered.v,
work/main_recovered.v) and a pure-Python ECP5-slice evaluator (graph.py).

VALIDATED: the EXACT same pipeline reproduces TEA{CALIBRATE_SENTINEL_9} from calib.

Pipeline:
  1. identify() : the display-clock domain is the clock net with exactly 13 FFs
     = 5 cd counter FFs (D-cone within the 13 depends only on themselves) + 8 shooting_flag FFs.
  2. ff_root()  : each shooting_flag FF's registered value:
        REGh_SD=="0" -> the M{h} input source wire ; else OFX{h} if M{h} wired else F{h}.
  3. eval engine (graph.py): LUT4 (A=lsb), PFUMX OFX0=M0?F1:F0, L6MUX OFX1=M1?FXB:FXA,
     CCU2C carry (authoritative yosys ccu2c_sim.vh), (inst,op) cycle guard.
  4. decode (locked by calib): rotl => out_b(i)=flag[i][(b-i)%8];
     recover flag[i][j]=out_{(i+j)%8}(i).
  5. address-map (perm+pol over the 5 cd bits) and the bit->FF assignment are derived per
     design from the format oracle (flag[0:4]=='TEA{', flag[24]=='}', all printable).
     For both calib and main the solution is UNIQUE.
"""
import sys, itertools
from graph import Netlist
from solve_final import identify
from solve_v2 import ff_root, truth_root, remap, sf_outputs

HEAD=[84,69,65,123]; TAIL=125
CALIB=[84,69,65,123,67,65,76,73,66,82,65,84,69,95,83,69,78,84,73,78,69,76,95,57,125]

def solve(path, full_target=None):
    nl=Netlist(path)
    cd,sf,din=identify(nl)
    tts=sf_outputs(nl,cd,sf)
    addrmaps=[(perm,tuple((pb>>p)&1 for p in range(5)))
              for perm in itertools.permutations(range(5)) for pb in range(32)]
    sols=set()
    detail=None
    for orient,jfun in [('rotl',lambda b,i:(b-i)%8),('rotr',lambda b,i:(b+i)%8)]:
        for (perm,pol) in addrmaps:
            outs={q:remap(tts[q],perm,pol) for q in sf}
            if full_target is not None:
                cons={b:[(i,(full_target[i]>>jfun(b,i))&1) for i in range(25)] for b in range(8)}
            else:
                cons={b:[(i,(HEAD[i]>>jfun(b,i))&1) for i in range(4)]+[(24,(TAIL>>jfun(b,24))&1)] for b in range(8)}
            opts={b:[q for q in sf if all(outs[q][i]==v for i,v in cons[b])] for b in range(8)}
            if any(not opts[b] for b in range(8)): continue
            def rec(i,used,cur):
                if i==8: yield dict(cur); return
                for q in opts[i]:
                    if q in used: continue
                    used.add(q); cur.append((i,q)); yield from rec(i+1,used,cur); cur.pop(); used.discard(q)
            for assign in rec(0,set(),[]):
                outsb={b:outs[assign[b]] for b in range(8)}
                flag=tuple(sum(outsb[(i+j)%8][i]<<j for j in range(8)) for i in range(25))
                if flag[0:4]!=tuple(HEAD) or flag[24]!=TAIL: continue
                if not all(32<=c<127 for c in flag): continue
                sols.add(flag)
                detail=(orient,perm,pol,dict(assign))
    return list(sols), detail, cd, sf

if __name__=='__main__':
    # 1) calib gate
    csol,cdet,_,_=solve('work/calib_recovered.v')
    calib_ok = (len(csol)==1 and list(csol[0])==CALIB)
    open('/tmp/vd_calib.txt','w').write('calib_candidates=%d calib_match=%d\n'%(len(csol),calib_ok))
    # 2) main
    msol,mdet,cd,sf=solve('work/main_recovered.v')
    out=[]
    out.append('calib_unique_and_match=%d'%calib_ok)
    out.append('main_num_candidates=%d'%len(msol))
    if len(msol)==1:
        flag=list(msol[0])
        out.append('len=%d'%len(flag))
        out.append('bytes_plus1000='+' '.join(str(c+1000) for c in flag))
        out.append('map=%r'%(mdet,))
    open('solve_vectorD_out.txt','w').write('\n'.join(out)+'\n')
    print('\n'.join(out))
