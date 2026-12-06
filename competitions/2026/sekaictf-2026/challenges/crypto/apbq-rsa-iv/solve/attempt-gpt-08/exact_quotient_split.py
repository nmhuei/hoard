#!/usr/bin/env python3
"""Exact quotient form of the transformed APBQ split.

Earlier attempts used the transformed relation basis A*h+d*n=0 and searched for a
small square-root/idempotent preimage z.  This script records a sharper exact
interpretation that is useful for checking future candidates and for avoiding a
false lead: once z is a square-root preimage, the full 9 cross-bilinear quotient
matrix is automatically rank one, so its rank does *not* add independent
constraints.

For the true non-trivial z = 2u+d:
    M*z = p*a - q*b
    h_i + (M*z)_i = 2*p*a_i
    h_i - (M*z)_i = 2*q*b_i
and therefore
    ((h_i+M_i z)*(h_j-M_j z))/(4*n) = a_i*b_j.
This immediately factors by gcd(h_i+M_i z,n) or gcd(h_i-M_i z,n), but finding
z remains the hard idempotent/square-root-preimage problem.
"""
from __future__ import annotations
from fractions import Fraction
from pathlib import Path
import ast, math, re, sys
import sympy as sp

ROOT = Path(__file__).resolve().parents[2]
HANDOUT = ROOT/'handout'/'crypto_apbq-rsa-iv'/'apbq-rsa-iv.py'
# Reuse the local small exact LLL relation-basis helper.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from apbq_common import parse_instance, relation_basis

def row(M,i): return [int(M[i,j]) for j in range(M.cols)]
def dot(a,b): return sum(int(x)*int(y) for x,y in zip(a,b))

def lambda_coeffs(M,h,n):
    inv=pow(h[0],-1,n)
    return [(int(M[0,j])*inv) % n for j in range(3)]

def lam(lc,z,n): return sum(lc[i]*int(z[i]) for i in range(3)) % n

def check_z(label,z,n,h,M,lc):
    z=[int(x) for x in z]
    X=[dot(row(M,i),z) for i in range(3)]
    print(f'[{label}] z bits:', [abs(v).bit_length() for v in z], 'lambda^2=1?', pow(lam(lc,z,n),2,n)==1)
    print(f'[{label}] X==±h pattern:', [X[i] == h[i] for i in range(3)], [X[i] == -h[i] for i in range(3)])
    # Cross quotient matrix.  It is integral for any z with lambda(z)^2=1 mod n.
    Q=[]; ok=True; nonzero=False; gcds=[]
    for i in range(3):
        rr=[]
        for j in range(3):
            num=(h[i]+X[i])*(h[j]-X[j])
            if num % (4*n): ok=False
            val=num//(4*n) if num%(4*n)==0 else None
            if val: nonzero=True
            rr.append(val)
        Q.append(rr)
        gp=math.gcd(abs(h[i]+X[i]),n)
        gm=math.gcd(abs(h[i]-X[i]),n)
        gcds.append((gp.bit_length() if gp else 0, gm.bit_length() if gm else 0, gp, gm))
    print(f'[{label}] cross quotient integral?', ok, 'nonzero?', nonzero)
    print(f'[{label}] gcd bitlengths for h±X:', [(a,b) for a,b,_,__ in gcds])
    # rank-one check is tautological: Q_ij=(h_i+X_i)*(h_j-X_j)/(4n)
    if ok:
        bad=[]
        for i in range(3):
            for j in range(3):
                for k in range(3):
                    for l in range(3):
                        if Q[i][j]*Q[k][l] != Q[i][l]*Q[k][j]:
                            bad.append((i,j,k,l)); break
        print(f'[{label}] quotient rank-one minors all zero?', not bad)
    for gpbits,gmbits,gp,gm in gcds:
        if 1<gp<n or 1<gm<n:
            print('FACTOR', gp if 1<gp<n else gm)
            return True
    return False

def main():
    n,c,h=parse_instance(); A,d=relation_basis(); M=A.adjugate(); lc=lambda_coeffs(M,h,n)
    print('n bits', n.bit_length(), 'h bits', [x.bit_length() for x in h])
    print('d bits', [abs(int(x)).bit_length() for x in d], 'lambda(d)=n-1?', lam(lc,[int(x) for x in d],n)==n-1)
    print('M row bit lengths')
    for i in range(3): print([abs(int(M[i,j])).bit_length() for j in range(3)])
    # Known trivial roots: z=d gives Mz=-h, z=-d gives Mz=h.
    check_z('trivial +d', [int(x) for x in d], n,h,M,lc)
    check_z('trivial -d', [-int(x) for x in d], n,h,M,lc)
    print('No non-trivial z was found by this diagnostic script; use check_z() to verify any future candidate before decrypting.')

if __name__ == '__main__': main()
