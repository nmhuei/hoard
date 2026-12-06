#!/usr/bin/env python3
"""Checksum CTF reverse-analysis helper (checksum recovery, not flag preimage)."""
import argparse
import re
import subprocess
import tarfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
BINARY = BASE / 'script' / 'checksum'
ARCHIVE = BASE / 'challenge' / 'checksum_v3.tar.gz'


def ensure_binary():
    if not BINARY.exists():
        with tarfile.open(ARCHIVE, 'r:gz') as ar:
            member = next(m for m in ar.getmembers() if m.name == 'checksum')
            with ar.extractfile(member) as stream, BINARY.open('wb') as out:
                import shutil
                shutil.copyfileobj(stream, out)
        BINARY.chmod(0o755)
    return BINARY


def run_variable(binary, variable):
    p = subprocess.run([str(binary)], input=variable+'\n', text=True,
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True)
    match = re.search(r'Checksum:\s*([0-9a-fA-F]{2})', p.stdout)
    if not match:
        raise RuntimeError(f'No checksum for {variable}: {p.stdout}')
    return int(match.group(1), 16)


def inspect_static(binary):
    from capstone import Cs, CS_ARCH_X86, CS_MODE_64
    from functools import lru_cache
    data = binary.read_bytes()
    syms = {}
    for line in subprocess.check_output(['nm', '-C', str(binary)], text=True).splitlines():
        m = re.search(r'^([0-9a-f]+) [tT] checksum::checksum_[0-9a-f]{40}_', line)
        if m:
            syms[int(m.group(1),16)] = line
    md = Cs(CS_ARCH_X86, CS_MODE_64)
    local = {}; edges = {}
    for addr in syms:
        # ELF .text VA - file offset == 0x1000 in this particular ELF.
        insts = md.disasm(data[addr-0x1000:addr-0x1000+160], addr)
        n = 0; subcalls = []
        for inst in insts:
            if inst.mnemonic == 'ret':
                break
            if inst.mnemonic == 'xor' and inst.op_str.startswith('byte ptr [rdi]'):
                n ^= int(inst.op_str.rsplit(',', 1)[1], 16)
            elif inst.mnemonic == 'not' and inst.op_str == 'byte ptr [rdi]':
                n ^= 0xff
            elif inst.mnemonic == 'call':
                dest = int(inst.op_str,16)
                if dest in syms:
                    subcalls.append(dest)
        local[addr] = n
        edges[addr] = subcalls

    @lru_cache(None)
    def effect(addr):
        n = local[addr]
        for dest in edges[addr]:
            n ^= effect(dest)
        return n

    roots = {
        'AZURE_API_KEY': 0x52b00,
        'DB_PASSWORD': 0x5ae60,
        'MANS_BEST_FRIEND': 0x5c5a0,
        'FLAG': 0x6aa00,
    }
    print(f'[*] Static functions: {len(syms)}')
    return {name: effect(addr) for name, addr in roots.items()}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--static', action='store_true', help='Also check entire function call graph (capstone required)')
    args = p.parse_args()
    binary = ensure_binary()
    names = ['AZURE_API_KEY', 'DB_PASSWORD', 'MANS_BEST_FRIEND', 'FLAG']
    actual = {name: run_variable(binary, name) for name in names}
    for name, value in actual.items():
        print(f'{name}: 0x{value:02x}')
    if args.static:
        computed = inspect_static(binary)
        for name in names:
            assert computed[name] == actual[name], (name, computed[name], actual[name])
        print('[+] Static computation matches the original binary for all variables')
    print('[!] FLAG checksum recovered; the full CTF flag is not yet recovered.')


if __name__ == '__main__':
    main()
