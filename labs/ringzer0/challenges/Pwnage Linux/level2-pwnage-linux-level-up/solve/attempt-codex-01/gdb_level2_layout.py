#!/usr/bin/env python3
import paramiko

HOST = "challenges.ringzer0ctf.com"
PORT = 10080
USER = "level2"
PASSWORD = "TJyK9lJwZrgqc8nIIF6o"

cmd = r'''cat > /tmp/codex_l2_gdb.cmd <<'GDB'
set pagination off
break level2.c:23
run < /dev/null
p &user
p &pass
p &command
p &shell
p shell
quit
GDB
gdb -q /levels/level2 -x /tmp/codex_l2_gdb.cmd 2>&1
rm -f /tmp/codex_l2_gdb.cmd
'''

c = paramiko.SSHClient()
c.set_missing_host_key_policy(paramiko.AutoAddPolicy())
c.connect(HOST, port=PORT, username=USER, password=PASSWORD, timeout=12)
stdin, stdout, stderr = c.exec_command(cmd, timeout=20)
print(stdout.read().decode("latin-1", "replace"))
print(stderr.read().decode("latin-1", "replace"))
c.close()
