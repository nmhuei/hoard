exec(open('analysis_probe.py').read().split("print('nodes'")[0])
from functools import reduce
import networkx as nx
md=Cs(CS_ARCH_X86,CS_MODE_64)
G=nx.DiGraph(); local={}; calls={}
for a in syms:
 ins=list(md.disasm(data[a-0x1000:a-0x1000+160],a))
 ins=ins[:next((i+1 for i,x in enumerate(ins) if x.mnemonic=='ret'),len(ins))]
 v=0; cc=[]
 for x in ins:
  if x.mnemonic=='xor' and x.op_str.startswith('byte ptr [rdi]'):v ^= int(x.op_str.split(',')[1],16)
  if x.mnemonic=='not' and x.op_str == 'byte ptr [rdi]':v ^= 0xff
  if x.mnemonic=='call' and int(x.op_str,16) in syms:cc.append(int(x.op_str,16))
 local[a]=v; calls[a]=cc; G.add_node(a)
 for y in cc:G.add_edge(a,y)
from functools import cache
@cache
def checksum(a): return reduce(int.__xor__,[local[a]]+[checksum(c) for c in calls[a]],0)
for root,name in [(0x52b00,'AZURE_API_KEY'),(0x5c5a0,'DB_PASSWORD'),(0x5ae60,'MANS_BEST_FRIEND'),(0x6aa00,'FLAG')]:
 chain=[root]
 while calls[chain[-1]]:
  cur=chain[-1]
  # nearest address among calls; source code often has last-added path nearest
  choices=calls[cur]
  c=min(choices,key=lambda c: abs(cur-c))
  if c in chain:break
  chain.append(c)
  if len(chain)>200:break
 diffs=[checksum(chain[i]) ^ (checksum(chain[i+1]) if i<len(chain)-1 else 0) for i in range(len(chain))]
 print(name,'checksum',hex(checksum(root)), 'chain length',len(chain),'bytes',bytes(diffs).hex())
 print('ascii  ',''.join(chr(i) if 32<=i<=126 else '.' for i in diffs))
 print('reverse',''.join(chr(i) if 32<=i<=126 else '.' for i in diffs[::-1]))
 print('addresses',list(map(hex,chain[:14])))
