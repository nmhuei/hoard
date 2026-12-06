#!/usr/bin/env python3
"""Reusable client for Bejeweled TUI game."""
import time, socket, re
import pyte

HOST = "bejeweled.chals.sekai.team"
PORT = 1337
ROWS, COLS = 50, 80

# board geometry (0-based screen coords)
#   gem(r,c): screen_row = 1 + 2*r  (r in 0..11), screen_col = 18 + 6*c (c in 0..6)
#   mouse (1-based): row = 2 + 2*r, col = 19 + 6*c
NR, NC = 12, 7

GEMS = "♣●♢♠▲♡◼"

class Game:
    def __init__(self, log=None):
        self.s = socket.create_connection((HOST, PORT), timeout=10)
        self.s.settimeout(0.3)
        self.screen = pyte.Screen(COLS, ROWS)
        self.stream = pyte.ByteStream(self.screen)
        self.rawlog = open(log, "wb") if log else None
        self.allbytes = bytearray()

    def pump(self, t=0.5):
        end = time.time() + t
        while time.time() < end:
            try:
                chunk = self.s.recv(65536)
            except socket.timeout:
                continue
            except Exception:
                break
            if not chunk:
                break
            self.stream.feed(chunk)
            self.allbytes += chunk
            if self.rawlog:
                self.rawlog.write(chunk); self.rawlog.flush()

    def drain(self, idle=0.03, maxt=1.0):
        """Read until the socket is idle for `idle` seconds (board settled) or maxt elapsed."""
        self.s.settimeout(idle)
        end = time.time() + maxt
        got_any = False
        while time.time() < end:
            try:
                chunk = self.s.recv(65536)
            except socket.timeout:
                if got_any:
                    break
                else:
                    # nothing yet; keep waiting a bit for first bytes
                    continue
            except Exception:
                break
            if not chunk:
                break
            self.stream.feed(chunk)
            self.allbytes += chunk
            got_any = True
            if self.rawlog:
                self.rawlog.write(chunk); self.rawlog.flush()
        return got_any

    def find_flag(self):
        import re as _re
        txt = self.allbytes.decode("utf-8", "replace")
        m = _re.search(r"(SEKAI\{[^}]*\}|sekai\{[^}]*\}|SeKaiCTF\{[^}]*\})", txt)
        return m.group(1) if m else None

    def display(self):
        return self.screen.display

    def click(self, mcol, mrow):
        self.s.sendall(f"\x1b[<0;{mcol};{mrow}M".encode())
        self.s.sendall(f"\x1b[<0;{mcol};{mrow}m".encode())

    def click_gem(self, r, c):
        self.click(19 + 6*c, 2 + 2*r)

    def board(self):
        """Return 12x7 grid of gem chars (or ' ' if blank)."""
        disp = self.screen.display
        g = []
        for r in range(NR):
            sr = 1 + 2*r
            row = []
            for c in range(NC):
                sc = 18 + 6*c
                ch = disp[sr][sc] if sr < len(disp) and sc < len(disp[sr]) else " "
                row.append(ch)
            g.append(row)
        return g

    def status(self):
        """Parse Time/Score/Level from left panel."""
        disp = self.screen.display
        txt = "\n".join(disp)
        def grab(pat):
            m = re.search(pat, txt)
            return m.group(1) if m else None
        return {
            "time": grab(r"Time:\s*([0-9]+)"),
            "score": grab(r"Score:\s*([0-9]+)"),
            "level": grab(r"Level:\s*([0-9]+)"),
            "next": grab(r"next:\s*([0-9]+)"),
        }

    def dump(self, tag=""):
        print(f"----- {tag} | status={self.status()} -----")
        for r in range(NR):
            print("  " + " ".join(self.board()[r]))

    def close(self):
        try:
            self.s.close()
        except Exception:
            pass
        if self.rawlog:
            self.rawlog.close()
