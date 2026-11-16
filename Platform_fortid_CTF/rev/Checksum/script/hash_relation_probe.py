"""Test candidate SHA1 content-addressed naming relations between generated nodes."""
exec(open('spine_probe.py').read().split('for root,name')[0])
import hashlib
from collections import Counter

found=[]
tries=Counter()
for a,cc in calls.items():
    if not cc:continue
    h=syms[a]
    bytes_children=b''.join(bytes.fromhex(syms[x]) for x in cc)
    text_children=''.join(syms[x] for x in cc).encode()
    joined=':'.join(syms[x] for x in cc).encode()
    loc=local[a]
    probes={
      'child-bytes':bytes_children,'child-hex':text_children,'joined-child-hashes':joined,
      'local+child-bytes':bytes([loc])+bytes_children,
      'child-bytes+local':bytes_children+bytes([loc]),
      'local+child-hex':bytes([loc])+text_children,
      'child-hex+local':text_children+bytes([loc]),
      'decimal+child-hex':str(loc).encode()+text_children,
      'hex+child-hex':f'{loc:02x}'.encode()+text_children,
      'child-hex+decimal':text_children+str(loc).encode(),
      'child-hex+hex':text_children+f'{loc:02x}'.encode(),
      'local-only-hex':f'{loc:02x}'.encode(),
      'local-only-decimal':str(loc).encode(),
      'code-bytes':data[a-0x1000:a-0x1000+16],
    }
    for tag,v in probes.items():
        tries[tag]+=1
        if hashlib.sha1(v).hexdigest()==h:found.append((tag,a,cc))
print('Nodes with children',sum(bool(x) for x in calls.values()))
print('SHA1 naming relation candidates',len(tries),'tested hashes',sum(tries.values()))
print('Matches',found[:25])
