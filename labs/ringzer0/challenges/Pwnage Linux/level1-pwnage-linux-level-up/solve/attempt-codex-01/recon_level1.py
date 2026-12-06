#!/usr/bin/env python3
import os, sys, time
from pwn import *

HOST='challenges.ringzer0ctf.com'
PORT=10080
USER='level1'
PASSWORD='level1'
NONCE=os.environ.get('VERIFY_NONCE','')

def main():
    context.log_level='error'
    s=ssh(user=USER, host=HOST, port=PORT, password=PASSWORD, timeout=12)
    cmds = [
        'printf "NONCE:%s\\n" "$VERIFY_NONCE"',
        'id',
        'pwd',
        'uname -a',
        'ls -la',
        'find /home -maxdepth 3 -type f -o -type d 2>/dev/null | sort',
        'find /home -maxdepth 4 -perm -4000 -type f -ls 2>/dev/null',
        'find / -perm -4000 -type f -ls 2>/dev/null | head -200',
    ]
    env = {'VERIFY_NONCE': NONCE}
    for cmd in cmds:
        print(f'### CMD: {cmd}')
        try:
            out=s.run(cmd, env=env).recvall(timeout=20).decode('latin-1','replace')
        except Exception as e:
            out=f'ERROR: {e}\n'
        print(out)
    s.close()

if __name__ == '__main__':
    main()
