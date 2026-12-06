ct = "erurFWI{@iu13qgq0pru3}"
def dec(s, sh):
    out = []
    for c in s:
        if c.isalpha():
            base = ord('A') if c.isupper() else ord('a')
            out.append(chr((ord(c)-base-sh) % 26 + base))
        else:
            out.append(c)  # digits/symbols pass through
    return ''.join(out)
flag = dec(ct, 3)  # Brutus -> 3 stab wounds -> Caesar shift 3
print(flag)
assert flag == "boroCTF{@fr13ndn0mor3}"
