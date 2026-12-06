#!/usr/bin/env python3
import os
import sys

import paramiko

host = os.environ.get("HOST", "challenges.ringzer0ctf.com")
port = os.environ.get("PORT", "10166")
user = os.environ.get("USER_NAME", "x64_user")
password = os.environ.get("PASS", "rztpwnx64")

remote_script = r'''
set +e
echo __BEGIN_RECON__
echo "=== id ==="; id
echo "=== uname ==="; uname -a
echo "=== pwd/home ==="; pwd; echo "$HOME"; ls -la "$HOME"
echo "=== cwd tree shallow ==="; find "$HOME" -maxdepth 2 -printf "%M %u %g %s %p\n" 2>/dev/null | sort
echo "=== root/home ==="; ls -la /; ls -la /home 2>/dev/null
echo "=== passwd users ==="; awk -F: "{print \$1\":\"\$3\":\"\$4\":\"\$6\":\"\$7}" /etc/passwd
echo "=== sudo ==="; sudo -l 2>&1
echo "=== caps ==="; getcap -r / 2>/dev/null | head -100
echo "=== suid ==="; find / -perm -4000 -type f -printf "%M %u %g %p\n" 2>/dev/null | sort
echo "=== writable dirs ==="; find / -maxdepth 3 -writable -type d -printf "%M %u %g %p\n" 2>/dev/null | sort | head -200
echo "=== processes ==="; ps auxww
echo "=== cron ==="; ls -la /etc/cron* 2>/dev/null; cat /etc/crontab 2>/dev/null
echo "=== candidate names ==="; find / -iname "*flag*" -o -iname "*pass*" 2>/dev/null | head -200
echo __END_RECON__
'''

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(
    host,
    port=int(port),
    username=user,
    password=password,
    look_for_keys=False,
    allow_agent=False,
    timeout=15,
    banner_timeout=15,
    auth_timeout=15,
)

stdin, stdout, stderr = client.exec_command(remote_script, timeout=90, get_pty=True)
out = stdout.read().decode("utf-8", "replace")
err = stderr.read().decode("utf-8", "replace")
sys.stdout.write(out)
sys.stderr.write(err)
status = stdout.channel.recv_exit_status()
client.close()
sys.exit(status)
