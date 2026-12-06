#!/usr/bin/env python3
import paramiko, shlex
py = r'''import subprocess,sys
arg='A'*1040
cmd=['gdb','-q','/levels/level1','-ex','set pagination off','-ex','break *0x804843b','-ex','run '+arg,'-ex','info registers eax esp ebp','-ex','quit']
subprocess.call(cmd)
'''
q=lambda s: "'"+s.replace("'","'\\''")+"'"
cmd="/usr/bin/python2 -c %s 2>&1 | head -100"%q(py)
c=paramiko.SSHClient(); c.set_missing_host_key_policy(paramiko.AutoAddPolicy())
c.connect('challenges.ringzer0ctf.com', port=10080, username='level1', password='level1', timeout=12)
stdin, stdout, stderr=c.exec_command(cmd, timeout=30)
print(stdout.read().decode('latin-1','replace'))
print(stderr.read().decode('latin-1','replace'))
c.close()
