#!/usr/bin/env python3
import base64
import sys

import paramiko

HOST = "challenges.ringzer0ctf.com"
PORT = 10168
USER = "x64_user"
PASS = "rztpwnx64"

REMOTE = (
    "import base64,os,sys;"
    "argv0=base64.b64decode(sys.argv[1]);"
    "args=[argv0]+[base64.b64decode(x) for x in sys.argv[2:]];"
    "r,w=os.pipe();"
    "pid=os.fork();"
    "\nif pid==0:\n"
    " os.dup2(w,1); os.dup2(w,2); os.close(r); os.close(w);"
    " os.execve(b'/Challenges/level4',args,{b'PATH':b'/usr/bin:/bin'});\n"
    "os.close(w);"
    "out=b''\n"
    "while True:\n"
    " chunk=os.read(r,4096)\n"
    " if not chunk: break\n"
    " out+=chunk\n"
    "_,status=os.waitpid(pid,0);"
    "sys.stdout.buffer.write(out);"
    "sys.exit(os.WEXITSTATUS(status) if os.WIFEXITED(status) else 128+os.WTERMSIG(status))"
)


def run_execve(argv0: bytes, args: list[bytes]) -> tuple[int, bytes, bytes]:
    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    client.connect(HOST, port=PORT, username=USER, password=PASS, timeout=15, banner_timeout=15, auth_timeout=15, look_for_keys=False, allow_agent=False)
    try:
        b64s = [base64.b64encode(argv0).decode()] + [base64.b64encode(a).decode() for a in args]
        cmd = "python3 -c " + repr(REMOTE) + " " + " ".join(repr(x) for x in b64s)
        _stdin, stdout, stderr = client.exec_command(cmd, timeout=10)
        out = stdout.read()
        err = stderr.read()
        rc = stdout.channel.recv_exit_status()
        return rc, out, err
    finally:
        client.close()
