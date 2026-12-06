from pwn import *
import time
context.log_level='warning'

def encode_char(ch):
    # char = chr(val+32) where val = sum(letter-'a'), token=4 letters, digit max 25 ('z')
    val = ord(ch) - 32
    assert 0 <= val, ch
    digs=[]
    n=val
    while n>0:
        d=min(25,n); digs.append(d); n-=d
    while len(digs)<4: digs.append(0)
    assert len(digs)<=4, ch
    return ''.join(chr(ord('a')+d) for d in digs)

def enc(s):
    return ' '.join(encode_char(c) for c in s)

def dec_token(t):
    return chr(sum(ord(c)-ord('a') for c in t)+32)
