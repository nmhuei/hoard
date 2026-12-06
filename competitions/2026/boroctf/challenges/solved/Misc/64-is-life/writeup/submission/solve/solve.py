import base64, os

d = "extracted/ctf_chunks"
items = []
for fn in os.listdir(d):
    idx = int(base64.b64decode(fn).decode())   # filename = base64 of chunk index
    content = open(os.path.join(d, fn), 'rb').read().decode()
    items.append((idx, content))
items.sort()

# each chunk = <b64char> + "40" pad; trailing chunks beyond the message are just "40"
b64 = ''.join(c[0] for i, c in items if c[0] != '4')
print(base64.b64decode(b64).decode())
