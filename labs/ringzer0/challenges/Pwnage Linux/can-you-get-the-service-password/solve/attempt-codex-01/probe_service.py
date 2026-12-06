#!/usr/bin/env python3
from pwn import remote
import os, time
host='challenges.ringzer0ctf.com'; port=10109
nonce=os.environ.get('NONCE','probe')
r=remote(host, port, timeout=8)
try:
    data=r.recv(timeout=3)
    print('BANNER_START')
    print(data.decode('latin1', errors='replace'))
    print('BANNER_END')
    r.sendline(nonce.encode())
    time.sleep(0.5)
    data2=r.recv(timeout=3)
    print('AFTER_NONCE_START')
    print(data2.decode('latin1', errors='replace'))
    print('AFTER_NONCE_END')
except Exception as e:
    print('ERR', repr(e))
finally:
    r.close()
