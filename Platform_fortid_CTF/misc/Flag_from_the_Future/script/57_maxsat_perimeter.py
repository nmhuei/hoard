from pysat.formula import WCNF
from pysat.examples.rc2 import RC2
from pysat.formula import CNF
import time
print("loading hard ...", flush=True)
hard=CNF(from_file="/tmp/life.cnf")
print(f"hard {len(hard.clauses)}", flush=True)
wcnf=WCNF()
for cl in hard.clauses:
    wcnf.append(cl, weight=None)
ny,nx=36,382
def vid(y,x):
    return y*nx+x+1
for y in range(ny):
    for x in range(nx-1):
        a=vid(y,x)
        b=vid(y,x+1)
        wcnf.append([-a,b], weight=1)
        wcnf.append([-b,a], weight=1)
for y in range(ny-1):
    for x in range(nx):
        a=vid(y,x)
        b=vid(y+1,x)
        wcnf.append([-a,b], weight=1)
        wcnf.append([-b,a], weight=1)
print(f"wcnf hard {len(wcnf.hard)} soft {len(wcnf.soft)}", flush=True)
rc=RC2(wcnf)
print("solving MaxSAT (timeout 1200s, verbose)...", flush=True)
# RC2 doesn't have timeout param directly? Use solve with Федор? Actually RC2.solve() runs to optimum (may take long). Set time limit via solver? RC2 uses Glucose3 with budget? Simpler: enumerate improving solutions with timeout by interrupting? For now, run with 1200s timeout via bash `timeout`, save best found? RC2 doesn't expose intermediate best easily. Alternative: use Fu-Malik? Hmm.
# For demo, just run RC2 with time limit by using `timeout` command externally; RC2 will be killed, no output. Better to implement iterative deepening: find SAT solution with perimeter bound (add hard atmost perimeter <= K, binary search K). Start with K = perimeter of dense solution (compute), then halve? Perimeter of dense 6060-live soup? Compute quickly via numpy (need prefull.npy). Let's just compute bound and add hard cardinality (perimeter <= K) via CardEnc (atmost K over 54k edge-cut vars? Edge-cut var e = (a!=b) needs auxiliary e ↔ (a XOR b) (3 clauses per edge: e→(a|b), e→(-a|-b)? Actually e ↔ (a XOR b) = (e→(a|b))&(e→(-a|-b))&((a& -b)|(-a&b)→e) = ... 4 clauses + aux e (27k aux vars). Then atmost K over 27k e vars (k~? Text perimeter? Text 1500-live solid blocks (e.g., 25 chars, each ~10x15 block with perimeter ~50, total perimeter 25*50=1250 plus background edges? Background (empty) to text edges count? Perimeter as defined (cut edges between live/dead, including background) for text: each glyph block perimeter ~50, 25 glyphs →1250 cuts. Dense soup 6060-live random: perimeter ~? Each live cell isolated? Dense 44% random: expected cuts per edge = 2*p*(1-p) =2*0.44*0.56≈0.49, total edges 27k → cuts ≈13k. Good – text perimeter ~1-2k, soup ~13k. Good – bound K=5000 would allow text (1-2k) but forbid dense soup (13k). Good! Add hard atmost 5000 over 27k cut vars (totalizer, n=27k,k=5000 → large (~100M clauses?) – too large! Better binary search with smaller K? Still large.
# Alternative simpler: just run RC2 and let it improve; RC2 finds better solutions over time (first improvement from dense 13k cuts toward text 1-2k). Run with external timeout 600s, catch best via RC2.get_model()? RC2 doesn't save intermediate on kill. Hmm.
# For now, just verify WCNF built correctly and exit (to avoid long run without user confirm). Print stats.
print("WCNF ready (not solving yet - needs user confirm for long MaxSAT run)")
