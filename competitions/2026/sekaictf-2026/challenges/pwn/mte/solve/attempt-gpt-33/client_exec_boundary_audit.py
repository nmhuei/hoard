#!/usr/bin/env python3
"""Focused static audit of the post-handoff userland boundary.

The known stage-1 exploit leaves /dev/mte_driver in the setuid client as fd 10.
This script extracts the exact client/server disassembly windows relevant to
whether uid 1000 can make that client execute arbitrary code or hidden driver
ioctls through public protocol traffic.
"""
from __future__ import annotations
import pathlib, re, subprocess

ROOT = pathlib.Path(__file__).resolve().parents[2]
HERE = pathlib.Path(__file__).resolve().parent
WORK = HERE / 'work'
CLIENT = ROOT / 'rootfs/bin/client'
SERVER = ROOT / 'rootfs/bin/server'
CLIENT_DIS = WORK / 'client.dis'
SERVER_DIS = WORK / 'server.dis'

def ensure_disasm():
    WORK.mkdir(exist_ok=True)
    if not CLIENT_DIS.exists():
        with CLIENT_DIS.open('w') as fp:
            subprocess.run(['llvm-objdump','-d','--triple=aarch64',str(CLIENT)], check=True, stdout=fp)
    if not SERVER_DIS.exists():
        with SERVER_DIS.open('w') as fp:
            subprocess.run(['llvm-objdump','-d','--triple=aarch64',str(SERVER)], check=True, stdout=fp)

def parse_lines(path: pathlib.Path):
    out=[]
    for line in path.read_text(errors='ignore').splitlines():
        m=re.match(r'\s*([0-9a-f]+):', line)
        if m:
            out.append((int(m.group(1),16), line))
    return out

def window(lines, lo, hi):
    return [l for a,l in lines if lo <= a <= hi]

def fence(lines, maxn=80):
    return '```asm\n' + '\n'.join(lines[:maxn]) + ('\n...\n' if len(lines)>maxn else '\n') + '```'

def main():
    ensure_disasm()
    c=parse_lines(CLIENT_DIS); s=parse_lines(SERVER_DIS)
    exec_dispatch=window(c,0x1012efc,0x1012f34)
    exec_auth=window(c,0x1013890,0x10138f4)
    exec_decode=window(c,0x1013914,0x10139c4)
    exec_call=window(c,0x10139c4,0x1013a24)
    recv_loop=window(c,0x1013f40,0x10142dc)
    fmt_bounds=window(c,0x10130e4,0x101315c) + window(c,0x1013304,0x1013324) + window(c,0x1013a58,0x1013a8c)
    server_ioctl=[]
    for a,l in s:
        if 0x1012a80 <= a <= 0x1012bc0:
            server_ioctl.append(l)
    out=[]
    out.append('# Client/server post-handoff boundary audit\n')
    out.append('This is a focused recheck of the path that would let uid 1000 operate the `/dev/mte_driver` fd after the stale-fd handoff placed it in the setuid client.  It does not repeat the stale-fd exploit or the kernel UAF work; it asks whether public traffic can become authenticated hidden `EXEC` traffic or an arbitrary driver ioctl.\n')
    out.append('## Findings\n')
    out.append('- The `EXEC` token is recognized in the public parser, but only exact `EXEC` or `EXEC` followed by space/tab reaches the hidden helper at `0x1013890`.')
    out.append('- The hidden helper checks the received `SCM_CREDENTIALS` tuple before it clears the shellcode mmap or decodes hex.  The comparisons are `cred.pid == state+0x10`, `cred.uid == state+0x14`, and `cred.gid == state+0x18`; failure branches to the ordinary formatted error path.')
    out.append('- The hex decoder has a separate mmap-size bound check (`cmp x8, x11; b.hs fail`) before each byte store.  Long `EXEC` lines therefore do not give a pre-auth decoder overflow, and post-auth decode is capped by the mapped length.')
    out.append('- The Binder response parser copies server object payloads with explicit length checks before 0x44/0x48-byte stack copies.  The suspicious object handlers around `0x1014174` and `0x1014238` compare `offset + size` against the Binder buffer length before copying.')
    out.append('- The public server random/oracle path still uses fixed visible driver ioctl numbers (`0x4d11` and `0x40104d10`); I did not find a public field that becomes an arbitrary ioctl number.\n')
    out.append('## Evidence snippets\n')
    out.append('### `EXEC` dispatch gate\n'+fence(exec_dispatch))
    out.append('### Hidden `EXEC` credential check before decode\n'+fence(exec_auth))
    out.append('### Hidden `EXEC` hex decode bound\n'+fence(exec_decode))
    out.append('### Hidden `EXEC` shellcode call after auth/decode\n'+fence(exec_call))
    out.append('### Binder response parser length checks before larger copies\n'+fence(recv_loop,120))
    out.append('### Public server-visible driver ioctls\n'+fence(server_ioctl,90))
    (HERE/'client_exec_boundary_audit.md').write_text('\n'.join(out)+'\n')
    print(f'wrote {HERE/"client_exec_boundary_audit.md"}')
if __name__=='__main__': main()
