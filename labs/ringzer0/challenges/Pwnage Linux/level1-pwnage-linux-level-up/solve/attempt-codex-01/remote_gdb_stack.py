#!/usr/bin/env python3
import paramiko, textwrap, time, os
HOST='challenges.ringzer0ctf.com'; PORT=10080; USER='level1'; PASSWORD='level1'
script='''set pagination off
break *0x804843b
run AAAA
info registers esp ebp eax
x/8wx $esp
quit
'''
c=paramiko.SSHClient(); c.set_missing_host_key_policy(paramiko.AutoAddPolicy())
c.connect(HOST, port=PORT, username=USER, password=PASSWORD, timeout=12)
sftp=c.open_sftp(); path='/tmp/codex_gdb_%d.txt'%int(time.time()); f=sftp.file(path,'w'); f.write(script); f.close(); sftp.close()
cmd='gdb -q /levels/level1 -x %s 2>&1 | head -80; rm -f %s' % (path,path)
stdin, stdout, stderr=c.exec_command(cmd, timeout=20)
print(stdout.read().decode('latin-1','replace'))
print(stderr.read().decode('latin-1','replace'))
c.close()
