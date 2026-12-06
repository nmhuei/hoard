ct = b'wzgzVASnS4|eE${J%`>h'
pt = bytes(c ^ 0x15 for c in ct)
print(pt.decode())
assert pt == b'boroCTF{F!ipP1n_0u+}'
