#!/usr/bin/env python3
import socket
import time

HOST = "challenges.ringzer0ctf.com"
PORT = 10235


class Conn:
    def __init__(self):
        self.s = socket.create_connection((HOST, PORT), timeout=5)
        self.s.setblocking(False)

    def close(self):
        self.s.close()

    def recv(self, seconds=0.8):
        end = time.time() + seconds
        out = []
        while time.time() < end:
            try:
                data = self.s.recv(8192)
                if not data:
                    break
                out.append(data)
                end = time.time() + 0.25
            except BlockingIOError:
                time.sleep(0.03)
        return b"".join(out)

    def send(self, text):
        if isinstance(text, str):
            text = text.encode()
        self.s.sendall(text)


def scenario(name, inputs):
    c = Conn()
    print(f"\n===== {name} =====")
    print(c.recv(1.2).decode("latin1", "replace"), end="")
    for item in inputs:
        print(f"\n>>> {item!r}")
        c.send(item)
        print(c.recv(1.0).decode("latin1", "replace"), end="")
    c.close()
    print()


scenario("add minimal then view", ["2\n", "alice\n", "baguette\n", "1\n"])
scenario("add numeric-ish then update", ["2\n", "A\n", "B\n", "3\n", "0\n", "C\n", "D\n", "1\n"])
scenario("update empty list index probes", ["3\n", "0\n", "X\n", "Y\n", "3\n", "-1\n", "X\n", "Y\n"])
scenario("long add fields", ["2\n", "A" * 128 + "\n", "B" * 128 + "\n", "1\n"])
scenario("format add fields", ["2\n", "%p %p %p %p\n", "%x %x %x %x\n", "1\n"])
