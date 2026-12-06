from pathlib import Path
import ast, re, math
import sympy as sp
from smalllll import lll
ROOT = Path(__file__).resolve().parents[2]
HANDOUT = ROOT/'handout'/'crypto_apbq-rsa-iv'/'apbq-rsa-iv.py'

def parse_instance():
    text=HANDOUT.read_text(); comment=text.split("'''",1)[1]
    n=int(re.search(r"n = (\d+)",comment).group(1))
    c=int(re.search(r"c = (\d+)",comment).group(1))
    h=ast.literal_eval(re.search(r"hints = (\[.*?\])",comment,re.S).group(1))
    return n,c,h

def relation_basis():
    n,c,h=parse_instance()
    inv=pow(h[0],-1,n)
    basis=[]
    for x in ([n,0,0],[(-h[1]*inv)%n,1,0],[(-h[2]*inv)%n,0,1]):
        d=-(x[0]*h[0]+x[1]*h[1]+x[2]*h[2])//n
        assert x[0]*h[0]+x[1]*h[1]+x[2]*h[2]+d*n==0
        basis.append(x+[d])
    L=lll(basis)
    A=sp.Matrix([r[:3] for r in L]); d=sp.Matrix([r[3] for r in L])
    det=int(A.det())
    if det == -n:
        A=-A; d=-d
    elif det != n:
        raise RuntimeError(f'bad det {det//n} rem {det%n}')
    return A,d

def decrypt_with_factor(p):
    n,c,h=parse_instance(); q=n//p
    assert p*q==n
    e=65537
    phi=(p-1)*(q-1)
    m=pow(c,pow(e,-1,phi),n)
    bs=m.to_bytes((m.bit_length()+7)//8,'big')
    return bs
