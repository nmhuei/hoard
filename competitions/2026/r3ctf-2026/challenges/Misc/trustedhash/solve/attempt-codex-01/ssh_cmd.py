#!/usr/bin/env python3
import json, sys, pexpect
from pathlib import Path
j=json.loads(Path('solve/attempt-codex-01/start_vm.json').read_text())
pw=j['credentials']['root_password']
cmd=' '.join(sys.argv[1:]) or 'true'
ssh_cmd="ssh -tt -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null -o PreferredAuthentications=password,keyboard-interactive -o PubkeyAuthentication=no -p 30976 root@challenge.ctf2026.r3kapig.com /run/current-system/sw/bin/bash -s"
child=pexpect.spawn(ssh_cmd, encoding='utf-8', timeout=20)
child.logfile_read=sys.stdout
while True:
    i=child.expect([r'[Pp]assword:', r'Permission denied', pexpect.EOF, pexpect.TIMEOUT])
    if i==0:
        child.sendline(pw)
        child.sendline(cmd)
        child.sendeof()
    elif i==1:
        sys.exit(2)
    elif i==2:
        sys.exit(child.exitstatus or 0)
    else:
        child.close(force=True); sys.exit(124)
