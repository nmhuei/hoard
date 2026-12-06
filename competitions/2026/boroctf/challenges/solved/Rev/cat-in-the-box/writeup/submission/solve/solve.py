#!/usr/bin/env python3
"""Recover the catbox URL purely from static analysis of handout/cat.
Key = password-table[29]; XOR-decode .rodata blobs -> https://files.catbox.moe/<key>.txt

Usage (run from this directory):
    pip install pyelftools
    python3 solve.py
Then: curl -s https://files.catbox.moe/ymweyc.txt
Flag: boroCTF{lEts_gO_B3y0nd_b1nar1e$}
"""
from elftools.elf.elffile import ELFFile
import struct

f = open("../../handout/cat", "rb")
elf = ELFFile(f)

def raw(addr, ln):
    for s in elf.iter_sections():
        a = s['sh_addr']; sz = s['sh_size']
        if a and a <= addr < a + sz and s['sh_type'] != 'SHT_NOBITS':
            f.seek(s['sh_offset'] + (addr - a))
            return f.read(ln)

# R_X86_64_RELATIVE addends from .rela.dyn (pointer table bytes are 0 in file)
relmap = {}
rd = elf.get_section_by_name('.rela.dyn')
d = rd.data()
for i in range(len(d) // 24):
    off, info, add = struct.unpack_from('<QQQ', d, i * 24)
    relmap[off] = add

ptr = 0x4020          # base of 50-entry pointer table in .data
addr29 = relmap[ptr + 29 * 8]
key = raw(addr29, 16).split(b'\x00')[0]   # "ymweyc"

pre = bytes(raw(0x2010, 25)[i] ^ key[i % len(key)] for i in range(25))  # "https://files.catbox.moe/"
suf = bytes(raw(0x2029,  4)[i] ^ key[i % len(key)] for i in range(4))   # ".txt"

print("key   :", key.decode())
print("URL   :", (pre + key + suf).decode())
