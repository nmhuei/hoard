#!/usr/bin/env python3
import os, sys, paramiko

HOST="challenges.ringzer0ctf.com"; PORT=10080
PW=os.environ.get("LEVEL3_PASSWORD","b130hOOfGftXUfmRZlgD")

REMOTE=r'''#!/usr/bin/python2
import subprocess, time
for l in range(1,128):
    a1="Y"*128
    a2="X"*l
    p=subprocess.Popen(["/levels/level3",a1,a2], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    t=time.time()
    while p.poll() is None and time.time()-t<0.3:
        time.sleep(0.01)
    if p.poll() is None:
        p.kill()
    out,err=p.communicate()
    if p.returncode != 0:
        print("L=%d RC=%s OUTLEN=%d ERRLEN=%d" % (l,p.returncode,len(out),len(err)))
print("DONE")
'''

def main():
    c=paramiko.SSHClient(); c.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    c.connect(HOST, port=PORT, username="level3", password=PW, timeout=12)
    path="/tmp/codex_l3lens.py"
    cmd="cat > %s <<'PY'\n%s\nPY\n/usr/bin/python2 %s; rm -f %s" % (path,REMOTE,path,path)
    _,out,err=c.exec_command(cmd, timeout=60)
    print(out.read().decode("latin-1","replace"), end="")
    e=err.read().decode("latin-1","replace")
    if e: print("STDERR:\n"+e)
    c.close()
if __name__=="__main__": sys.exit(main())
