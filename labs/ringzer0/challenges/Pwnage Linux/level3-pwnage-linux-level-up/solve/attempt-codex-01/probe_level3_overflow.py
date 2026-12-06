#!/usr/bin/env python3
import os, sys, paramiko

HOST="challenges.ringzer0ctf.com"; PORT=10080
PW=os.environ.get("LEVEL3_PASSWORD","b130hOOfGftXUfmRZlgD")

def main():
    c=paramiko.SSHClient(); c.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    c.connect(HOST, port=PORT, username="level3", password=PW, timeout=12)
    a1="Y"*128
    a2="X"*127
    cmd=(
        "gdb -q -batch "
        "-ex 'set pagination off' "
        "-ex 'break 33' "
        "-ex 'run {a1} {a2}' "
        "-ex 'bt' "
        "-ex 'frame 1' "
        "-ex 'print &buf' "
        "-ex 'print $ebp' "
        "-ex 'x/180wx &buf' "
        "/levels/level3"
    ).format(a1=a1, a2=a2)
    _,out,err=c.exec_command(cmd, timeout=30)
    print(out.read().decode("latin-1","replace"), end="")
    e=err.read().decode("latin-1","replace")
    if e: print("STDERR:\n"+e)
    c.close()
if __name__=="__main__": sys.exit(main())
