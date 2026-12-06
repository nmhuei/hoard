#!/usr/bin/env python3
import os
import stat
import time

import paramiko

HOST = "challenges.ringzer0ctf.com"
PORT = 10080
USER = "level2"
PASSWORD = "TJyK9lJwZrgqc8nIIF6o"

c = paramiko.SSHClient()
c.set_missing_host_key_policy(paramiko.AutoAddPolicy())
c.connect(HOST, port=PORT, username=USER, password=PASSWORD, timeout=12)
path = "/tmp/codex_probe_%d.sh" % int(time.time())
sftp = c.open_sftp()
with sftp.file(path, "w") as f:
    f.write("#!/bin/sh\necho PROBE_OK\nid\n")
sftp.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IXUSR)
sftp.close()
for cmd in ["ls -l %s" % path, "%s; echo rc:$?" % path, "/bin/sh %s; echo rc:$?" % path]:
    stdin, stdout, stderr = c.exec_command(cmd, timeout=10)
    print("###", cmd)
    print(stdout.read().decode("latin-1", "replace"))
    print(stderr.read().decode("latin-1", "replace"))
c.exec_command("rm -f %s" % path, timeout=5)[1].channel.recv_exit_status()
c.close()
