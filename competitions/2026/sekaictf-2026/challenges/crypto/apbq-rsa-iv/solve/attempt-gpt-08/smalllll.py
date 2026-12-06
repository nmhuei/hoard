from fractions import Fraction

def dot(a,b): return sum(x*y for x,y in zip(a,b))
def gs(B):
    n=len(B); m=len(B[0])
    Bstar=[[Fraction(0) for _ in range(m)] for __ in range(n)]
    mu=[[Fraction(0) for _ in range(n)] for __ in range(n)]
    norm=[Fraction(0) for _ in range(n)]
    for i in range(n):
        v=[Fraction(x) for x in B[i]]
        for j in range(i):
            if norm[j]==0:
                mu[i][j]=Fraction(0)
            else:
                mu[i][j]=sum(Fraction(B[i][k])*Bstar[j][k] for k in range(m))/norm[j]
            if mu[i][j]:
                for k in range(m): v[k]-=mu[i][j]*Bstar[j][k]
        Bstar[i]=v
        norm[i]=sum(x*x for x in v)
    return mu,norm

def nearest(fr):
    # round to nearest integer, half away? standard nearest
    n,d=fr.numerator, fr.denominator
    if n>=0: return (2*n+d)//(2*d)
    else: return - ((-2*n+d)//(2*d))

def lll(B, delta=Fraction(99,100), max_iter=10000):
    B=[list(map(int,row)) for row in B if any(row)]
    n=len(B); k=1; it=0
    mu,norm=gs(B)
    while k<n:
        it+=1
        if it>max_iter: raise RuntimeError('lll iter')
        # size reduce from k-1 down to 0
        for j in range(k-1,-1,-1):
            q=nearest(mu[k][j])
            if q:
                B[k]=[B[k][i]-q*B[j][i] for i in range(len(B[0]))]
                mu,norm=gs(B)
        if norm[k] >= (delta - mu[k][k-1]*mu[k][k-1]) * norm[k-1]:
            k+=1
        else:
            B[k],B[k-1]=B[k-1],B[k]
            mu,norm=gs(B)
            k=max(k-1,1)
    return B
