#!/usr/bin/env python3
import paramiko
c=paramiko.SSHClient(); c.set_missing_host_key_policy(paramiko.AutoAddPolicy())
c.connect('challenges.ringzer0ctf.com', port=10080, username='level1', password='level1', timeout=12)
cmd='command -v python python2 python3 perl gcc cc gdb setarch; echo /tmp perms; ls -ld /tmp; id'
stdin, stdout, stderr=c.exec_command(cmd, timeout=10)
print(stdout.read().decode()); print(stderr.read().decode())
c.close()
