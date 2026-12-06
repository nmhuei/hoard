#!/usr/bin/env python3
"""Check whether 160-bit symbol names contain consecutive MT19937 getrandbits(160) outputs.
Uses out-of-sample prediction: untemper the first 624 words, then reconstruct the
state to predict subsequent raw MT32 words. Tolerates neither skips nor shuffles.
"""
exec(open('spine_probe.py').read().split('for root,name')[0])
import random

def rshift(y, n):
 x=y
 for i in range(6):x=y^(x>>n)
 return x

def lshift(y,n,mask):
 x=y
 for i in range(8):x=y^((x<<n)&mask)
 return x&0xffffffff

def untemper(y):
 y = rshift(y,18)
 y = lshift(y,15,0xefc60000)
 y = lshift(y,7,0x9d2c5680)
 y = rshift(y,11)
 return y

def test(seq,label):
 # Each 160-bit Python getrandbits value is assembled from 5 MT outputs, first low 32 bits.
 words=[]
 for a in seq:
  v=int(syms[a],16)
  words.extend([(v>>(32*i))&0xffffffff for i in range(5)])
 if len(words)<=625:return
 cloned=random.Random()
 cloned.setstate((3,tuple([untemper(x) for x in words[:624]]+[624]),None))
 predictions=[cloned.getrandbits(32) for _ in range(min(100,len(words)-624))]
 n=sum(x==y for x,y in zip(predictions,words[624:]))
 print(label,'names',len(seq),'predicted matches',n,'of',len(predictions),'example',hex(predictions[0]),hex(words[624]))

if __name__=='__main__':
 for name,lo,hi in [('AZURE',0x41840,0x52b00),('DB',0x52b10,0x5ae60),('DOG',0x5ae70,0x5c5a0),('FLAG',0x5c5b0,0x6aa00)]:
  a=sorted(x for x in syms if lo<=x<=hi and calls[x]);test(a,name)
 print('Self-test:')
 R=random.Random(43241)
 original=[R.getrandbits(32) for _ in range(700)]
 cl=random.Random();cl.setstate((3,tuple([untemper(x) for x in original[:624]]+[624]),None))
 print('predicts actual MT output?',all(cl.getrandbits(32)==v for v in original[624:]))
