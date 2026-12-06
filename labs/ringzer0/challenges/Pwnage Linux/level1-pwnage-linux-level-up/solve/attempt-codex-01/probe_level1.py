#!/usr/bin/env python3
import os, shlex, sys, time
import paramiko
HOST='challenges.ringzer0ctf.com'; PORT=10080; USER='level1'; PASSWORD='level1'
NONCE=os.environ.get('VERIFY_NONCE','')
CMDS=[
 'printf "NONCE:%s\\n" "$VERIFY_NONCE"',
 'cat /home/level1/readme; echo',
 'printf ".pass="; cat /home/level1/.pass; echo',
 'ls -l /levels/level1; file /levels/level1 2>/dev/null || true',
 'strings -a /levels/level1 | sed -n "1,120p"',
 'for a in "" A test level1 level2 $(cat /home/level1/.pass); do echo "--- arg:$a"; /levels/level1 $a </dev/null 2>&1 | head -20; done',
 'echo "--- stdin test"; printf "AAAA\\n" | /levels/level1 2>&1 | head -20',
]

def run(c, cmd, timeout=12):
    env=f'export VERIFY_NONCE={shlex.quote(NONCE)}; '
    stdin, stdout, stderr=c.exec_command(env+cmd, timeout=timeout)
    out=stdout.read().decode('latin-1','replace')
    err=stderr.read().decode('latin-1','replace')
    rc=stdout.channel.recv_exit_status()
    print(f'### CMD: {cmd}\n### RC: {rc}')
    print(out, end='' if out.endswith('\n') else '\n')
    if err:
        print('### STDERR')
        print(err, end='' if err.endswith('\n') else '\n')

def main():
    c=paramiko.SSHClient(); c.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    c.connect(HOST, port=PORT, username=USER, password=PASSWORD, timeout=12, banner_timeout=12, auth_timeout=12)
    for cmd in CMDS: run(c, cmd)
    c.close()
if __name__=='__main__': main()
