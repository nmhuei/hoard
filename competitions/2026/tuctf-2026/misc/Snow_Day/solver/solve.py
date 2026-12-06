import codecs
import os
import re
import socket
import sys
import time
from collections import deque
from urllib.parse import urlparse

FONT_3X5 = {
    "010/101/111/101/101": "A",
    "110/101/110/101/110": "B",
    "011/100/100/100/011": "C",
    "110/101/101/101/110": "D",
    "111/100/110/100/111": "E",
    "111/100/110/100/100": "F",
    "011/100/101/101/011": "G",
    "101/101/111/101/101": "H",
    "111/010/010/010/111": "I",
    "001/001/001/101/010": "J",
    "101/110/100/110/101": "K",
    "100/100/100/100/111": "L",
    "101/111/111/101/101": "M",
    "110/101/101/101/101": "N",
    "010/101/101/101/010": "O",
    "110/101/110/100/100": "P",
    "010/101/101/011/001": "Q",
    "110/101/110/101/101": "R",
    "011/100/010/001/110": "S",
    "111/010/010/010/010": "T",
    "101/101/101/101/111": "U",
    "101/101/101/101/010": "V",
    "101/101/111/111/101": "W",
    "101/101/010/101/101": "X",
    "101/101/010/010/010": "Y",
    "111/001/010/100/111": "Z",
    "111/101/101/101/111": "0",
    "010/110/010/010/111": "1",
    "111/001/111/100/111": "2",
    "111/001/111/001/111": "3",
    "101/101/111/001/001": "4",
    "111/100/111/001/111": "5",
    "111/100/111/101/111": "6",
    "111/001/001/010/010": "7",
    "111/101/111/101/111": "8",
    "111/101/111/001/111": "9",
}

FLAG_RE = re.compile(r"TUCTF\{[^}]+\}")
BLOCKED = {"59", "137", "67", "103", "188", "203"}
DIR_KEYS = {(-1, 0): b"w", (1, 0): b"s", (0, -1): b"a", (0, 1): b"d"}


class Term80x24:
    def __init__(self, cols=80, rows=24):
        self.cols = cols
        self.rows = rows
        self.grid = [[" " for _ in range(cols)] for _ in range(rows)]
        self.fg = [["" for _ in range(cols)] for _ in range(rows)]
        self.bg = [["" for _ in range(cols)] for _ in range(rows)]
        self.r = 0
        self.c = 0
        self.cur_fg = ""
        self.cur_bg = ""
        self.saved_pos = (0, 0)
        self._buf = ""

    def feed_bytes(self, data):
        self.feed_text(data.decode("utf-8", errors="replace"))

    def feed_text(self, text):
        s = self._buf + text
        self._buf = ""
        i = 0
        n = len(s)
        while i < n:
            ch = s[i]
            if ch == "\x1b":
                if i + 1 >= n:
                    self._buf = s[i:]
                    break
                nxt = s[i + 1]
                if nxt == "[":
                    j = i + 2
                    while j < n and not (0x40 <= ord(s[j]) <= 0x7E):
                        j += 1
                    if j >= n:
                        self._buf = s[i:]
                        break
                    self._handle_csi(s[i + 2 : j], s[j])
                    i = j + 1
                    continue
                if nxt == "]":
                    j = i + 2
                    while j < n and s[j] != "\x07" and s[j : j + 2] != "\x1b\\":
                        j += 1
                    if j >= n:
                        self._buf = s[i:]
                        break
                    i = j + (2 if s[j : j + 2] == "\x1b\\" else 1)
                    continue
                if nxt == "7":
                    self.saved_pos = (self.r, self.c)
                elif nxt == "8":
                    self.r, self.c = self.saved_pos
                elif nxt == "c":
                    self.__init__(self.cols, self.rows)
                i += 2
                continue
            if ch == "\r":
                self.c = 0
            elif ch == "\n":
                self.r = min(self.rows - 1, self.r + 1)
            elif ch == "\b":
                self.c = max(0, self.c - 1)
            elif ch == "\t":
                self.c = min(self.cols - 1, (self.c // 8 + 1) * 8)
            elif ord(ch) >= 32:
                if 0 <= self.r < self.rows and 0 <= self.c < self.cols:
                    self.grid[self.r][self.c] = ch
                    self.fg[self.r][self.c] = self.cur_fg
                    self.bg[self.r][self.c] = self.cur_bg
                self.c += 1
            i += 1

    def _parse_ints(self, params, default=1):
        if params.startswith("?"):
            params = params[1:]
        if not params:
            return [default]
        return [int(p) if p.isdigit() else default for p in params.split(";")]

    def _clear_cell(self, r, c):
        self.grid[r][c] = " "
        self.fg[r][c] = ""
        self.bg[r][c] = ""

    def _handle_csi(self, params, cmd):
        if cmd in ("H", "f"):
            vals = self._parse_ints(params, 1)
            r = (vals[0] if len(vals) >= 1 else 1) - 1
            c = (vals[1] if len(vals) >= 2 else 1) - 1
            self.r = max(0, min(self.rows - 1, r))
            self.c = max(0, min(self.cols - 1, c))
        elif cmd == "J":
            mode = self._parse_ints(params, 0)[0]
            if mode in (2, 3):
                for rr in range(self.rows):
                    for cc in range(self.cols):
                        self._clear_cell(rr, cc)
            elif mode == 0:
                for cc in range(max(0, self.c), self.cols):
                    self._clear_cell(self.r, cc)
                for rr in range(self.r + 1, self.rows):
                    for cc in range(self.cols):
                        self._clear_cell(rr, cc)
        elif cmd == "K":
            mode = self._parse_ints(params, 0)[0]
            if 0 <= self.r < self.rows:
                if mode == 0:
                    for cc in range(max(0, self.c), self.cols):
                        self._clear_cell(self.r, cc)
                elif mode == 1:
                    for cc in range(0, min(self.cols, self.c + 1)):
                        self._clear_cell(self.r, cc)
                elif mode == 2:
                    for cc in range(self.cols):
                        self._clear_cell(self.r, cc)
        elif cmd == "A":
            self.r = max(0, self.r - self._parse_ints(params, 1)[0])
        elif cmd == "B":
            self.r = min(self.rows - 1, self.r + self._parse_ints(params, 1)[0])
        elif cmd == "C":
            self.c = min(self.cols - 1, self.c + self._parse_ints(params, 1)[0])
        elif cmd == "D":
            self.c = max(0, self.c - self._parse_ints(params, 1)[0])
        elif cmd == "G":
            self.c = max(0, min(self.cols - 1, self._parse_ints(params, 1)[0] - 1))
        elif cmd == "d":
            self.r = max(0, min(self.rows - 1, self._parse_ints(params, 1)[0] - 1))
        elif cmd == "m":
            if params == "":
                self.cur_fg = ""
                self.cur_bg = ""
                return
            parts = params.split(";")
            idx = 0
            while idx < len(parts):
                p = parts[idx]
                if p in ("", "0"):
                    self.cur_fg = ""
                    self.cur_bg = ""
                    idx += 1
                elif p == "38" and idx + 2 < len(parts) and parts[idx + 1] == "5":
                    self.cur_fg = parts[idx + 2]
                    idx += 3
                elif p == "48" and idx + 2 < len(parts) and parts[idx + 1] == "5":
                    self.cur_bg = parts[idx + 2]
                    idx += 3
                elif p == "39":
                    self.cur_fg = ""
                    idx += 1
                elif p == "49":
                    self.cur_bg = ""
                    idx += 1
                else:
                    idx += 1
        elif cmd == "s":
            self.saved_pos = (self.r, self.c)
        elif cmd == "u":
            self.r, self.c = self.saved_pos

    def dump_lines(self):
        return ["".join(row) for row in self.grid]


def resolve_target():
    url = os.environ.get("CTF_TARGET_URL") or os.environ.get("TARGET_URL")
    if url:
        if "://" not in url:
            url = "tcp://" + url
        parsed = urlparse(url)
        if parsed.hostname and parsed.port:
            return parsed.hostname, int(parsed.port)
    host = os.environ.get("CTF_HOST")
    port = os.environ.get("CTF_PORT")
    if host and port:
        return host, int(port)
    candidates = []
    cdir = os.environ.get("CTF_CHALLENGE_DIR")
    if cdir:
        candidates.append(os.path.join(cdir, "challenge", "README.md"))
        candidates.append(os.path.join(cdir, "README.md"))
    here = os.path.dirname(os.path.abspath(__file__))
    candidates.append(os.path.join(here, "challenge", "README.md"))
    candidates.append(os.path.join(here, "README.md"))
    for path in candidates:
        if os.path.isfile(path):
            with open(path, "r", encoding="utf-8", errors="replace") as f:
                txt = f.read()
            m = re.search(r"\bnc\s+([A-Za-z0-9.\-]+)\s+(\d+)\b", txt)
            if m:
                return m.group(1), int(m.group(2))
    return "chal.tuctf.com", 30009


def connect_retry(host, port):
    last_err = None
    for _ in range(10):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(4.0)
        try:
            s.connect((host, port))
            return s
        except Exception as exc:
            last_err = exc
            s.close()
            time.sleep(0.3)
    raise RuntimeError(f"Failed to connect to {host}:{port}: {last_err}")


def recv_until(s, term, dec, pred, timeout=3.0):
    t0 = time.time()
    while time.time() - t0 < timeout:
        s.settimeout(0.025)
        try:
            d = s.recv(16384)
            if d:
                term.feed_text(dec.decode(d))
                if pred(term):
                    return True
        except socket.timeout:
            if pred(term):
                return True
    return pred(term)


def drain(s, term, dec, sec=0.2):
    t0 = time.time()
    while time.time() - t0 < sec:
        s.settimeout(0.02)
        try:
            d = s.recv(16384)
            if d:
                term.feed_text(dec.decode(d))
        except socket.timeout:
            pass


def has_color(term, col):
    for r in range(1, 20):
        for c in range(80):
            if term.fg[r][c] == col or term.bg[r][c] == col:
                return True
    return False


def get_map_grid(term):
    grid = []
    for r in range(1, 20):
        top = [term.fg[r][c] for c in range(9, 70)]
        grid.append(top)
        if r < 19:
            bot = [term.bg[r][c] for c in range(9, 70)]
            grid.append(bot)
    return grid


def find_player(grid):
    for y, row in enumerate(grid):
        for x, v in enumerate(row):
            if v in ("214", "223"):
                return (y, x)
    return None


def find_color(grid, col):
    return [(y, x) for y, row in enumerate(grid) for x, v in enumerate(row) if v == col]


def read_yard_code(term):
    rows = []
    for r in range(1, 20):
        rows.append([term.fg[r][c] for c in range(80)])
        rows.append([term.bg[r][c] for c in range(80)])
    pts29 = [(ri, ci) for ri, row in enumerate(rows) for ci, col in enumerate(row) if col == "29"]
    if not pts29:
        raise RuntimeError("Yard sign not visible on screen")
    r0 = min(p[0] for p in pts29)
    r1 = max(p[0] for p in pts29)
    c0 = min(p[1] for p in pts29)
    c1 = max(p[1] for p in pts29)
    pts231 = [(ri, ci) for ri in range(r0, r1 + 1) for ci in range(c0, c1 + 1) if rows[ri][ci] == "231"]
    char_r0 = min(p[0] for p in pts231) if pts231 else r0
    lines = [
        "".join("1" if rows[ri][ci] == "231" else "0" for ci in range(c0, c1 + 1))
        for ri in range(char_r0, char_r0 + 5)
    ]
    chars = []
    for offset in (1, 5, 9, 13):
        pat = "/".join(line[offset : offset + 3] for line in lines)
        match = FONT_3X5.get(pat)
        if match is None:
            match = min(FONT_3X5.items(), key=lambda kv: sum(1 for a, b in zip(pat, kv[0]) if a != b))[1]
        chars.append(match)
    return "".join(chars)


def radio_cmd(s, term, dec, cmd):
    prev21 = term.dump_lines()[21].strip()
    prev22 = term.dump_lines()[22].strip()
    s.sendall(b"/")
    recv_until(
        s,
        term,
        dec,
        lambda t: t.dump_lines()[22].lstrip().startswith("Radio:") or t.dump_lines()[22].lstrip().startswith(">"),
        1.5,
    )
    s.sendall((cmd + "\r").encode())
    recv_until(
        s,
        term,
        dec,
        lambda t: not t.dump_lines()[22].lstrip().startswith("Radio:")
        and not t.dump_lines()[22].lstrip().startswith(">")
        and (t.dump_lines()[22].strip() != prev22 or t.dump_lines()[21].strip() != prev21),
        2.0,
    )
    drain(s, term, dec, 0.2)


def top_up_fuel(s, term, dec, unit, code):
    s.sendall(b" ")
    drain(s, term, dec, 0.35)
    for _ in range(6):
        r0 = term.dump_lines()[0].strip()
        m = re.search(r"\]\s+(\d+)\s+Dawn", r0)
        if not m:
            break
        cur = int(m.group(1))
        if cur >= 195:
            break
        amt = min(cur, 200 - cur)
        if amt <= 0:
            break
        radio_cmd(s, term, dec, f"transfer {unit} {amt} {code}")


def bfs_path(grid, start, goals):
    h, w = len(grid), len(grid[0])
    goal_set = set(goals)
    q = deque([start])
    parent = {start: None}
    reached = None
    while q:
        y, x = q.popleft()
        if (y, x) in goal_set:
            reached = (y, x)
            break
        for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            ny, nx = y + dy, x + dx
            if 0 <= ny < h and 0 <= nx < w and (ny, nx) not in parent:
                if grid[ny][nx] not in BLOCKED:
                    parent[(ny, nx)] = (y, x)
                    q.append((ny, nx))
    if reached is None:
        return None
    path = []
    cur = reached
    while cur is not None:
        path.append(cur)
        cur = parent[cur]
    path.reverse()
    return path


def wait_settle(s, term, dec):
    drain(s, term, dec, 0.20)
    p1 = find_player(get_map_grid(term))
    drain(s, term, dec, 0.18)
    p2 = find_player(get_map_grid(term))
    if p1 != p2:
        drain(s, term, dec, 0.16)
        p2 = find_player(get_map_grid(term))
    return p2


def extract_flag(term):
    m = FLAG_RE.search("\n".join(term.dump_lines()))
    return m.group(0) if m else None


def solve():
    host, port = resolve_target()
    s = connect_retry(host, port)
    dec = codecs.getincrementaldecoder("utf-8")("replace")
    term = Term80x24()
    try:
        recv_until(s, term, dec, lambda t: len(t.dump_lines()[10].strip()) > 0, 4.0)
        drain(s, term, dec, 0.25)
        s.sendall(b"2")
        recv_until(
            s,
            term,
            dec,
            lambda t: "Fuel" in t.dump_lines()[0]
            and "Darlene:" in (t.dump_lines()[21] + t.dump_lines()[22])
            and has_color(t, "29"),
            5.0,
        )
        drain(s, term, dec, 0.25)

        r0_start = term.dump_lines()[0].strip()
        unit = re.search(r"Unit\s+(\d+)", r0_start).group(1)
        code = read_yard_code(term)
        top_up_fuel(s, term, dec, unit, code)

        s.sendall(b"m")
        recv_until(s, term, dec, lambda t: "City map:" in t.dump_lines()[20], 3.0)
        drain(s, term, dec, 0.25)

        grid = get_map_grid(term)
        g_pts = find_color(grid, "203")
        if not g_pts:
            raise RuntimeError("County General target not found on map")
        goal_map = {}
        h, w = len(grid), len(grid[0])
        for gy, gx in g_pts:
            for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                ay, ax = gy + dy, gx + dx
                if 0 <= ay < h and 0 <= ax < w and grid[ay][ax] not in BLOCKED:
                    goal_map[(ay, ax)] = (gy, gx)
        if not goal_map:
            for gy, gx in g_pts:
                goal_map[(gy, gx)] = (gy, gx)

        t_start = time.time()
        misses = 0
        stalls = 0
        while time.time() - t_start < 120:
            flag = extract_flag(term)
            if flag:
                return flag

            drain(s, term, dec, 0.03)
            grid = get_map_grid(term)
            pos = find_player(grid)
            if pos is None:
                misses += 1
                if "City map:" not in term.dump_lines()[20]:
                    s.sendall(b"m")
                    recv_until(s, term, dec, lambda t: "City map:" in t.dump_lines()[20], 1.5)
                if misses > 15:
                    break
                drain(s, term, dec, 0.15)
                continue
            misses = 0

            if pos in goal_map:
                red_y, red_x = goal_map[pos]
                if (red_y, red_x) != pos:
                    s.sendall(DIR_KEYS[(red_y - pos[0], red_x - pos[1])])
                    recv_until(s, term, dec, lambda t: extract_flag(t) is not None, 3.0)
                    drain(s, term, dec, 0.2)
                flag = extract_flag(term)
                if flag:
                    return flag
                s.sendall(b" ")
                wait_settle(s, term, dec)
                continue

            r0 = term.dump_lines()[0].strip()
            mf = re.search(r"\]\s+(\d+)\s+Dawn", r0)
            if mf and int(mf.group(1)) < 90:
                top_up_fuel(s, term, dec, unit, code)
                grid = get_map_grid(term)
                pos = find_player(grid)
                if pos is None:
                    continue

            path = bfs_path(grid, pos, list(goal_map.keys()))
            if not path or len(path) < 2:
                time.sleep(0.25)
                continue

            dy = path[1][0] - pos[0]
            dx = path[1][1] - pos[1]
            seg_len = 1
            while seg_len + 1 < len(path) and (
                path[seg_len + 1][0] - path[seg_len][0],
                path[seg_len + 1][1] - path[seg_len][1],
            ) == (dy, dx):
                seg_len += 1
            target = path[seg_len]
            key = DIR_KEYS[(dy, dx)]
            next_cell = grid[pos[0] + dy][pos[1] + dx]

            if seg_len >= 5:
                s.sendall(key)
                t_seg = time.time()
                stop_dist = 3 if next_cell == "60" else 2
                while time.time() - t_seg < 3.5:
                    drain(s, term, dec, 0.025)
                    p = find_player(get_map_grid(term))
                    if p is None:
                        break
                    rem = (target[0] - p[0]) * dy + (target[1] - p[1]) * dx
                    off = (p[0] - pos[0]) * dx - (p[1] - pos[1]) * dy
                    if off != 0 or rem <= stop_dist:
                        break
                s.sendall(b" ")
                p_after = wait_settle(s, term, dec)
                stalls = 0 if p_after != pos else stalls + 1
            elif seg_len == 1 and next_cell == "60" and stalls < 2:
                s.sendall(key)
                time.sleep(0.065)
                s.sendall(b" ")
                p_after = wait_settle(s, term, dec)
                stalls = 0 if p_after != pos else stalls + 1
            else:
                s.sendall(key)
                t_p = time.time()
                while time.time() - t_p < 0.8:
                    drain(s, term, dec, 0.02)
                    p = find_player(get_map_grid(term))
                    if p is not None and p != pos:
                        s.sendall(b" ")
                        break
                else:
                    s.sendall(b" ")
                p_after = wait_settle(s, term, dec)
                stalls = 0 if p_after != pos else stalls + 1

        flag = extract_flag(term)
        if not flag:
            raise RuntimeError("Flag not captured before timeout")
        return flag
    finally:
        try:
            s.sendall(b"q")
        except Exception:
            pass
        s.close()


if __name__ == "__main__":
    print(solve())
