#!/usr/bin/env python3
import paramiko

HOST = "challenges.ringzer0ctf.com"
PORT = 10180
USER = "pwnage_x86_64"
PASS = "m86e99Q230W701L"

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(HOST, port=PORT, username=USER, password=PASS, timeout=20,
               banner_timeout=20, auth_timeout=20, look_for_keys=False, allow_agent=False)
sftp = client.open_sftp()
for path in ["/home/pwnage_x86_64/tmp", "tmp"]:
    try:
        print("LIST", path)
        for attr in sftp.listdir_attr(path):
            print(attr.longname)
    except Exception as e:
        print("FAILED", path, repr(e))
sftp.close()
client.close()
