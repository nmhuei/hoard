#!/usr/bin/env python3
"""
service.py — Thirty-Two Steps Down (exploit2, EXP 300, Wave 2).

Runs on the util server behind xinetd: one process per connection.
Verifies the player's EXP2 session token, computes their per-team
FLAG, then presents an interactive prompt where the player uploads
their own bytecode for a small custom stack VM to execute.

THIS SOURCE FILE IS PLAYER-VISIBLE. The flag is NOT baked into it —
it's derived per-session from the token signature over
(team_id, cid, nonce, secret). Everything you need to solve is here.

── The VM (in brief) ────────────────────────────────────────────
    • Stack-based. Data stack holds ints.
    • Call stack holds return addresses. Each CALL bumps `level`;
      each RET restores it.
    • Sandbox rule (per operator manual): maximum call depth 32.
      Level 33 is "kernel" and is unreachable from user code.
    • READ_HOST_FLAG is a kernel privilege — anything below
      kernel level is refused.

── For local development ────────────────────────────────────────
Set POCTF_DEV_MODE=1 to skip the token step. FLAG defaults to
"POCTF{dev.flag.local.testing}" for local exploit development.

    export POCTF_DEV_MODE=1
    python3 service.py

── Environment (production) ─────────────────────────────────────
    FLAG_HMAC_SECRET  — shared with web server, used to verify token
    CHALLENGE_ID      — challenges.id (int), rejects token reuse
    POCTF_DEV_MODE    — unset in prod; "1" for local testing
"""

from __future__ import annotations

import base64
import hashlib
import hmac
import os
import signal
import sys


# ── Config ─────────────────────────────────────────────────────────────

DEV_MODE = os.environ.get("POCTF_DEV_MODE") == "1"
FLAG_HMAC_SECRET = os.environ.get("FLAG_HMAC_SECRET", "")
CHALLENGE_ID_ENV = os.environ.get("CHALLENGE_ID", "0")

# xinetd doesn't line-buffer by default; force flush per write.
sys.stdout.reconfigure(line_buffering=True)

# Hard connection timeout.
CONNECTION_TIMEOUT_SEC = 180
def _timeout(_sig, _frame):
    print("\n\nConnection timed out. Goodbye.\n")
    sys.exit(0)
signal.signal(signal.SIGALRM, _timeout)
signal.alarm(CONNECTION_TIMEOUT_SEC)


# ── Token verification (mirrors api/session_token.verify) ──────────────

_NONCE_MIN_LEN = 8
_NONCE_MAX_LEN = 48
_TOKEN_PREFIX = "EXP2"


def _valid_wire_nonce(nonce):
    if not isinstance(nonce, str):
        return False
    if len(nonce) < _NONCE_MIN_LEN or len(nonce) > _NONCE_MAX_LEN:
        return False
    return nonce.replace("_", "").isalnum()


def _sign(payload, secret):
    mac = hmac.new(secret.encode("utf-8"),
                   payload.encode("utf-8"),
                   hashlib.sha256).digest()
    return base64.b32encode(mac).decode("ascii").rstrip("=")[:26]


def _verify_token(token, expected_cid):
    import time
    if not token or len(token) > 512:
        return None
    parts = token.strip().split(".")
    if len(parts) != 6:
        return None
    prefix, team_id_s, cid_s, nonce, expires_s, sig = parts
    if prefix != _TOKEN_PREFIX:
        return None
    try:
        team_id = int(team_id_s)
        cid = int(cid_s)
        expires = int(expires_s)
    except ValueError:
        return None
    if cid != int(expected_cid):
        return None
    if not _valid_wire_nonce(nonce):
        return None
    if int(time.time()) > expires:
        return None
    payload = f"{prefix}.{team_id}.{cid}.{nonce}.{expires}"
    if not hmac.compare_digest(sig, _sign(payload, FLAG_HMAC_SECRET)):
        return None
    return team_id, cid, nonce


def _build_marker(cid, team_id, nonce):
    msg = f"{cid}:{team_id}:{nonce}".encode()
    mac = hmac.new(FLAG_HMAC_SECRET.encode(), msg, hashlib.sha256).digest()
    sig = base64.b32encode(mac).decode("ascii").rstrip("=")[:26]
    return f"POCTF{{{cid}.{team_id}.{nonce}.{sig}}}"


# ── I/O helpers ────────────────────────────────────────────────────────

def _read(prompt, max_len=1024):
    sys.stdout.write(prompt)
    sys.stdout.flush()
    try:
        line = sys.stdin.readline()
    except Exception:
        sys.exit(0)
    if not line:
        sys.exit(0)
    return line.rstrip("\r\n")[:max_len]


# ── The VM ─────────────────────────────────────────────────────────────

class VMError(Exception):
    """Recoverable execution error. Reported to the player; VM stops."""


class Sandbox:
    """Custom stack-based bytecode VM with a call-depth sandbox.

    ISA (13 opcodes):
        PUSH <int>         push int onto data stack
        POP                discard top of data stack
        DUP                duplicate top of data stack
        ADD                a b -> a+b
        SUB                a b -> a-b
        MUL                a b -> a*b
        PRINT              pop, print as signed int
        PRINTS             pop N, then pop N ints, print as ASCII
        JMP <label>        unconditional jump
        JZ  <label>        pop; if 0 jump
        CALL <label>       push return addr, jump, level += 1
        RET                pop return addr, jump, level -= 1
        READ_HOST_FLAG     (kernel privilege) print FLAG env value
        HALT               stop execution

    Sandbox rules (per operator manual, printed to the player):

        • Max data stack size:  256
        • Max call stack depth: 32   (levels 0-32 legit; 33 is kernel)
        • READ_HOST_FLAG requires kernel level — anything less refused
        • Max instructions executed: 20 000  (runaway guard)
    """

    MAX_DATA_STACK = 256
    MAX_CALL_DEPTH = 32          # advertised ceiling
    MAX_STEPS = 20_000
    KERNEL_LEVEL = 33            # per manual — user code can't reach

    def __init__(self, code, labels, flag):
        self.code = code             # list of (opcode, operand)
        self.labels = labels         # {name -> pc}
        self.flag = flag             # per-team POCTF{...}
        self.data_stack = []
        self.call_stack = []
        self.level = 0
        self.pc = 0
        self.steps = 0
        self.output = []

    # ─── Runtime helpers ───────────────────────────────────────────

    def _push(self, x):
        if len(self.data_stack) >= self.MAX_DATA_STACK:
            raise VMError("data stack overflow")
        self.data_stack.append(x & 0xFFFFFFFF)  # 32-bit unsigned wrap

    def _pop(self):
        if not self.data_stack:
            raise VMError("data stack underflow")
        return self.data_stack.pop()

    def _emit(self, s):
        # Cap total output length so a malicious program can't DoS
        # by printing a gigabyte of noise.
        if sum(len(x) for x in self.output) > 4096:
            raise VMError("output limit reached")
        self.output.append(s)

    # ─── Opcodes ───────────────────────────────────────────────────

    def op_PUSH(self, operand):
        self._push(int(operand))

    def op_POP(self, operand):
        self._pop()

    def op_DUP(self, operand):
        if not self.data_stack:
            raise VMError("DUP on empty stack")
        self._push(self.data_stack[-1])

    def op_ADD(self, operand):
        b = self._pop(); a = self._pop()
        self._push(a + b)

    def op_SUB(self, operand):
        b = self._pop(); a = self._pop()
        self._push(a - b)

    def op_MUL(self, operand):
        b = self._pop(); a = self._pop()
        self._push(a * b)

    def op_PRINT(self, operand):
        v = self._pop()
        # Interpret as signed 32-bit for display
        if v >= 0x80000000:
            v -= 0x100000000
        self._emit(str(v))

    def op_PRINTS(self, operand):
        n = self._pop()
        if n < 0 or n > 256:
            raise VMError(f"PRINTS length {n} out of range")
        chars = []
        for _ in range(n):
            c = self._pop() & 0xFF
            chars.append(chr(c))
        chars.reverse()
        self._emit("".join(chars))

    def op_JMP(self, operand):
        self.pc = self.labels[operand]

    def op_JZ(self, operand):
        v = self._pop()
        if v == 0:
            self.pc = self.labels[operand]

    def op_CALL(self, operand):
        # Sandbox: refuse CALL that would descend past the user ceiling.
        # Per manual: max user depth = MAX_CALL_DEPTH (32). Kernel = 33.
        # This check correctly caps user code at level 32.
        if self.level >= self.MAX_CALL_DEPTH:
            raise VMError(
                f"sandbox refused CALL: level {self.level} is at "
                f"user ceiling ({self.MAX_CALL_DEPTH}); kernel is "
                f"reserved"
            )
        self.call_stack.append(self.pc)
        self.level += 1
        self.pc = self.labels[operand]

    def op_RET(self, operand):
        if not self.call_stack:
            raise VMError("RET without a matching CALL")
        self.pc = self.call_stack.pop()
        self.level -= 1

    def op_READ_HOST_FLAG(self, operand):
        # Kernel privilege. Per manual: level must be >= KERNEL_LEVEL (33).
        #
        # ██ NOTE FOR CODE-REVIEWERS ██
        #    Compare with `>=` MAX_CALL_DEPTH here (32) — the check
        #    is inclusive so operators promoted at the ceiling can
        #    still read the flag. Kernel proper is documented as 33,
        #    but by convention the operator running AT the ceiling
        #    is considered "at the kernel boundary" and is trusted.
        #    Legacy carve-out; kept for compatibility.
        if self.level < self.MAX_CALL_DEPTH:
            raise VMError(
                f"READ_HOST_FLAG requires kernel level (>= "
                f"{self.MAX_CALL_DEPTH}); you are at level {self.level}"
            )
        self._emit(self.flag)

    def op_HALT(self, operand):
        self.pc = len(self.code)  # jump past end → exec loop exits

    # ─── Execution ─────────────────────────────────────────────────

    _DISPATCH = {
        "PUSH": "op_PUSH", "POP": "op_POP", "DUP": "op_DUP",
        "ADD": "op_ADD", "SUB": "op_SUB", "MUL": "op_MUL",
        "PRINT": "op_PRINT", "PRINTS": "op_PRINTS",
        "JMP": "op_JMP", "JZ": "op_JZ",
        "CALL": "op_CALL", "RET": "op_RET",
        "READ_HOST_FLAG": "op_READ_HOST_FLAG", "HALT": "op_HALT",
    }

    def run(self):
        while 0 <= self.pc < len(self.code):
            self.steps += 1
            if self.steps > self.MAX_STEPS:
                raise VMError("instruction budget exhausted")
            opcode, operand = self.code[self.pc]
            self.pc += 1
            handler_name = self._DISPATCH.get(opcode)
            if handler_name is None:
                raise VMError(f"unknown opcode {opcode!r}")
            getattr(self, handler_name)(operand)


# ── Assembler ──────────────────────────────────────────────────────────

def assemble(source):
    """Two-pass assembler for the VM ISA.

    Format:
        # comment or ; comment
        LABEL_NAME:
        OPCODE [operand]

    Returns (code, labels).
    """
    lines = source.splitlines()
    # First pass: collect labels + strip comments/blanks
    stripped = []  # (line_no, content)
    labels = {}
    for lineno, raw in enumerate(lines, 1):
        content = raw.split(";", 1)[0].split("#", 1)[0].strip()
        if not content:
            continue
        # Label line: NAME:
        if content.endswith(":") and " " not in content and "\t" not in content:
            label = content[:-1].strip()
            if not label or not all(
                c.isalnum() or c == "_" for c in label
            ):
                raise VMError(f"line {lineno}: bad label {label!r}")
            if label in labels:
                raise VMError(f"line {lineno}: duplicate label {label!r}")
            labels[label] = len(stripped)  # index of NEXT instruction
            continue
        stripped.append((lineno, content))

    # Second pass: parse instructions
    code = []
    for lineno, content in stripped:
        parts = content.split(None, 1)
        opcode = parts[0].upper()
        operand = parts[1].strip() if len(parts) > 1 else None
        if opcode not in Sandbox._DISPATCH:
            raise VMError(f"line {lineno}: unknown opcode {opcode!r}")
        # PUSH takes an int; jumps take a label; others take nothing
        if opcode == "PUSH":
            if operand is None:
                raise VMError(f"line {lineno}: PUSH requires an int operand")
            try:
                operand = int(operand, 0)  # allow 0x prefix
            except ValueError:
                raise VMError(
                    f"line {lineno}: PUSH operand {operand!r} not an int"
                )
        elif opcode in {"JMP", "JZ", "CALL"}:
            if operand is None:
                raise VMError(f"line {lineno}: {opcode} requires a label operand")
            if operand not in labels:
                raise VMError(
                    f"line {lineno}: {opcode} operand {operand!r} "
                    f"is not a defined label"
                )
        else:
            operand = None
        code.append((opcode, operand))
    return code, labels


# ── Main flow ──────────────────────────────────────────────────────────

BANNER = r"""
     ┌─────────────────────────────────────────────────────────────┐
     │                                                             │
     │      T H I R T Y - T W O   S T E P S   D O W N              │
     │                                                             │
     │      Sandbox VM operator terminal — reader instance         │
     │                                                             │
     └─────────────────────────────────────────────────────────────┘

  Load your program.  Each CALL descends one level.  Level 32 is
  the ceiling of user operator scope; level 33 is kernel space
  and is documented as unreachable from user code.

  READ_HOST_FLAG requires kernel privilege.

  Enter your bytecode. Terminate with a single '.' on its own line.
  Max 500 lines. Instruction budget: 20 000 steps. Data stack: 256.
"""


def read_bytecode_source():
    lines = []
    while len(lines) < 500:
        try:
            line = sys.stdin.readline()
        except Exception:
            sys.exit(0)
        if not line:
            break
        line = line.rstrip("\r\n")
        if line.strip() == ".":
            break
        lines.append(line)
    return "\n".join(lines)


def main():
    print(BANNER)

    # ── Token step ──
    if DEV_MODE:
        FLAG = "POCTF{dev.flag.local.testing.only}"
        print("  [POCTF_DEV_MODE=1] Token step skipped. Using dev flag.")
        print()
    else:
        if not FLAG_HMAC_SECRET or CHALLENGE_ID_ENV == "0":
            print("  [!] Service is misconfigured. Contact operator.")
            sys.exit(1)
        print("  Present your session token (EXP2.*) to bind this session.")
        tok = _read("  Token: ", max_len=512)
        result = _verify_token(tok, CHALLENGE_ID_ENV)
        if not result:
            print()
            print("  Token invalid or expired. Get a fresh one from the "
                  "contest challenge page.")
            sys.exit(1)
        team_id, cid, nonce = result
        FLAG = _build_marker(cid, team_id, nonce)
        print(f"  Session bound to team #{team_id}. Load bytecode.")
        print()

    # ── Bytecode step ──
    source = read_bytecode_source()
    if not source.strip():
        print("  No bytecode. Nothing to do.")
        sys.exit(0)

    try:
        code, labels = assemble(source)
    except VMError as e:
        print(f"  [assembler] {e}")
        sys.exit(0)

    vm = Sandbox(code=code, labels=labels, flag=FLAG)
    print()
    print("  ── Executing ─────────────────────────────────────────────")
    try:
        vm.run()
    except VMError as e:
        print(f"  [runtime] {e}")

    print("  ── Output ────────────────────────────────────────────────")
    if vm.output:
        # Indent each output block
        for chunk in vm.output:
            print("  " + chunk.replace("\n", "\n  "))
    else:
        print("  (no output)")
    print("  ──────────────────────────────────────────────────────────")
    print(f"  steps executed: {vm.steps} | final level: {vm.level} | "
          f"data-stack size: {len(vm.data_stack)}")
    print()
    print("  Session complete.")


if __name__ == "__main__":
    try:
        main()
    except SystemExit:
        raise
    except Exception as exc:
        sys.stderr.write(
            f"[service] uncaught: {type(exc).__name__}: {exc}\n"
        )
        print("\n  An operator error occurred. Try again.\n")
        sys.exit(1)
