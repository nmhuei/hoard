#!/usr/bin/env python3
"""Author-side offline checks for proposed Checksum challenge model.

Reads a plaintext from the terminal without printing or saving it. This script
checks ONLY whether length and ASCII-XOR are consistent with the reverse-
engineered binary. A match is necessary only under the proposed model and
never establishes that the original plaintext can be uniquely recovered.
"""
import getpass
from functools import reduce
from operator import xor

if __name__=='__main__':
    secret=getpass.getpass('Enter original flag/secret (not displayed or saved): ')
    encoded=secret.encode('utf-8')
    b=reduce(xor,encoded,0)
    print('UTF-8 byte length:',len(encoded))
    print('XOR of plaintext bytes:',f'0x{b:02x}')
    print('Length model suggests 34 bytes:',len(encoded)==34)
    print('Static FLAG checksum matches 0x39:',b==0x39)
    print('Correct FortID format:',secret.startswith('FortID{') and secret.endswith('}'))
    if secret.startswith('FortID{') and secret.endswith('}'):
        payload=secret[7:-1]
        v=reduce(xor,payload.encode('utf-8'),0)
        print('Payload byte length:',len(payload.encode('utf-8')))
        print('Payload XOR:',f'0x{v:02x}')
        print('Payload XOR predicted 0x1d:',v==0x1d)
    print('This test cannot prove actual flag recoverability.')
