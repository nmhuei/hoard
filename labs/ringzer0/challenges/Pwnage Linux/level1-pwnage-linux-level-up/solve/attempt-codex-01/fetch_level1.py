#!/usr/bin/env python3
import paramiko, os
HOST='challenges.ringzer0ctf.com'; PORT=10080; USER='level1'; PASSWORD='level1'
out='/work/solve/attempt-codex-01/level1.bin'
c=paramiko.Transport((HOST, PORT)); c.connect(username=USER, password=PASSWORD)
s=paramiko.SFTPClient.from_transport(c)
s.get('/levels/level1', out)
s.close(); c.close()
print('fetched', out, os.path.getsize(out))
