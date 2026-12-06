import ast, zlib, pickletools
from pathlib import Path

def load_pk(path='../../handout/crypto_needle-in-a-multivariate-sekai/pk.sobj'):
    b=zlib.decompress(open(path,'rb').read())
    s=None
    for op,arg,pos in pickletools.genops(b):
        if op.name=='BINUNICODE' and isinstance(arg,str) and len(arg)>1000:
            s=arg; break
    if s is None: raise ValueError('matrix payload not found')
    toks=s.split(); n=int(len(toks)**0.5)
    assert n*n==len(toks)
    return [[int(tok,32) for tok in toks[i*n:(i+1)*n]] for i in range(n)]

def load_sigs(path='../../handout/crypto_needle-in-a-multivariate-sekai/output.txt'):
    return ast.literal_eval(open(path).read())
