#!/usr/bin/env python3
from pwn import *
context.binary='./level1.bin'; context.log_level='error'
p=process(['./level1.bin', cyclic(1200)])
p.wait()
print('rc', p.poll())
core=p.corefile
print('eip', hex(core.eip), 'offset', cyclic_find(core.eip))
print('esp', hex(core.esp))
