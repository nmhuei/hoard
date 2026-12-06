#!/usr/bin/env python3
"""Create an ephemeral binary variant with two XOR-immediate changes, preserving
the same one-byte FLAG output. Does NOT recover the original secret.
"""
from pathlib import Path
import subprocess
import tempfile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

b=bytearray(Path('checksum').read_bytes())
md=Cs(CS_ARCH_X86,CS_MODE_64)
for a in (0x6aa00,0x6a9f0):
    found=False
    for ins in md.disasm(b[a-0x1000:a-0x1000+64],a):
        if ins.mnemonic=='ret':break
        if ins.mnemonic=='xor' and ins.op_str.startswith('byte ptr [rdi]'):
            pos=ins.address-0x1000+ins.size-1
            before=b[pos];b[pos]^=1
            print(f'Patched {hex(a)} XOR immediate {hex(before)} -> {hex(b[pos])}')
            found=True;break
    if not found:raise RuntimeError('No suitable patch site '+hex(a))
with tempfile.TemporaryDirectory(prefix='checksum_forge_') as d:
    from os import chmod
    p=Path(d)/'checksum';p.write_bytes(b);chmod(p,0o755)
    for who in ('checksum',str(p)):
        proc=subprocess.run([str(Path('checksum').resolve()) if who=='checksum' else who],input='FLAG\n',text=True,capture_output=True)
        print(who,'exit',proc.returncode,'output',proc.stdout.strip().splitlines()[-2:])
    import compare_generated_builds
    before=compare_generated_builds.fingerprints(Path('checksum').resolve())
    after=compare_generated_builds.fingerprints(p)
    print('Total generated functions identical:',before[0]==after[0])
    print('Root hashes identical:',before[1]==after[1])
    print('Multiset of generated node hashes identical:',before[2]==after[2])
