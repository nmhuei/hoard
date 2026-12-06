#!/usr/bin/env python3
import os
import stat
import shlex
import paramiko

HOST = "challenges.ringzer0ctf.com"
PORT = 10180
USER = "pwnage_x86_64"
PASS = "m86e99Q230W701L"

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(HOST, port=PORT, username=USER, password=PASS, timeout=20,
               banner_timeout=20, auth_timeout=20, look_for_keys=False, allow_agent=False)

def run(cmd):
    stdin, stdout, stderr = client.exec_command("bash -lc " + shlex.quote(cmd), timeout=30)
    out = stdout.read().decode("utf-8", "replace")
    err = stderr.read().decode("utf-8", "replace")
    code = stdout.channel.recv_exit_status()
    print(f"$ {cmd}\n{out}", end="")
    if err:
        print("--- stderr ---\n" + err, end="")
    print(f"--- exit {code} ---")
    return code, out, err

for cmd in [
    "ls -ld flag flag/racedata.flag tmp racedata; stat -c '%a %U %G %n' flag flag/racedata.flag tmp racedata",
    "./racedata </dev/null || true",
    "printf 'test\\n' | ./racedata || true",
    "strings -a racedata | sed -n '1,120p'",
]:
    run(cmd)

sftp = client.open_sftp()
sftp.get("/home/pwnage_x86_64/racedata", "racedata.remote")
mode = sftp.stat("/home/pwnage_x86_64/racedata").st_mode
os.chmod("racedata.remote", stat.S_IMODE(mode))
sftp.close()
client.close()
print("downloaded racedata.remote")
