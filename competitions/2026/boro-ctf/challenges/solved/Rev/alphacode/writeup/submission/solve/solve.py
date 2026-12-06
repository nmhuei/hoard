import ac as A, time
from pwn import remote, context
context.log_level='warning'

# AlphaCode gauntlet solver
# Language RE: zm declares a string var (next line = encoded value); zz di pushes a var;
# zz fi reads one stdin line; zz fr duplicates top; zz dx walks backward in input history;
# zz fo prints join(stack)+newline then discards all but top; ex exits.
# Character encoding: each char = 4-letter token; char = chr(sum(ord(t)-ord('a'))+32).

def DI(s):
    """Push literal string s onto the stack."""
    return ["zm a", A.enc(s), "zz di", "a"]

def APP_INPUT(k):
    """Append (to existing stack frame) the k-back input via fr+dx*k."""
    return ["zz fr"] + ["zz dx"] * k

def APP_LIT(s):
    """Append literal string s (fr keeps context, then DI pushes new)."""
    return ["zz fr"] + DI(s)

def build():
    """Build the .ac program that satisfies the gauntlet:
    Input: 3 lines (in1, in2, in3 in read order).
    Output line 1: Hello I am {in3}, and I like {in2}.
    Output line 2: I hate {in1}.
    """
    prog = ["zz fi", "zz fi", "zz fi"]      # read all 3; stack top = in3
    prog += DI("Hello I am ")
    prog += APP_INPUT(1)                     # in3 (1x dx)
    prog += APP_LIT(", and I like ")
    prog += APP_INPUT(2)                     # in2 (2x dx)
    prog += APP_LIT(".")
    prog += ["zz fo"]                        # print line 1; keep top="."
    prog += DI("I hate ")
    prog += APP_INPUT(3)                     # in1 (3x dx, wraps)
    prog += APP_LIT(".")
    prog += ["zz fo"]                        # print line 2
    return prog

def gauntlet():
    prog = build()
    r = remote('po812e1n90q6.boroctf.com', 58298, timeout=25)
    r.recvuntil(b'gauntlet\n')
    r.sendline(b'2')
    r.recvuntil(b'finish!)\n')
    r.send(('\n'.join(prog + ['ex'])).encode() + b'\n\n\n')
    time.sleep(3)
    out = b''
    while True:
        try:
            c = r.recv(timeout=4)
            if not c:
                break
            out += c
        except:
            break
    r.close()
    return out.decode(errors='replace')

if __name__ == '__main__':
    print(gauntlet())
