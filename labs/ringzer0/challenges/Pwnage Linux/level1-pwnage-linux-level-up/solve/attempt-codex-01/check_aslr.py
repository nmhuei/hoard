#!/usr/bin/env python3
import paramiko, time
c=paramiko.SSHClient(); c.set_missing_host_key_policy(paramiko.AutoAddPolicy())
c.connect('challenges.ringzer0ctf.com', port=10080, username='level1', password='level1', timeout=12)
for cmd in ['cat /proc/sys/kernel/randomize_va_space', 'setarch i386 -R /bin/true; echo setarch_rc:$?', 'setarch linux32 -R /bin/true; echo setarch2_rc:$?', 'setarch i686 -R /bin/true; echo setarch3_rc:$?']:
    stdin, stdout, stderr=c.exec_command(cmd, timeout=10)
    print('###',cmd); print(stdout.read().decode()); print(stderr.read().decode())
c.close()
