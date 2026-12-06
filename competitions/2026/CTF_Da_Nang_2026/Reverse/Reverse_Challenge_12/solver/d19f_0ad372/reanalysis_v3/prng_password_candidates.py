import random, hashlib, string, itertools, base64, binascii
from pathlib import Path
suffix='3ba30d527d'
sha='0ad372171fcc693dffd0edfbcb4e8f9fb4d8fdda80545bcf71995d86bf768aec'
keys=[suffix, 'sample_'+suffix, 'lattice_'+suffix, 'decision_'+suffix, sha, sha[:16], sha[-16:], 'LatticeAuth'+suffix, suffix+'LatticeAuth']
alphabets={
 'printable': ''.join(chr(i) for i in range(32,127)),
 'ascii_letters_digits': string.ascii_letters+string.digits,
 'lower_digits': string.ascii_lowercase+string.digits,
 'hex': '0123456789abcdef',
 'base64url': string.ascii_letters+string.digits+'-_',
 'ctf': string.ascii_letters+string.digits+'_{}-',
}

def seed_ints(k):
    outs=[]
    try: outs.append(('inthex', int(k[:16],16)))
    except Exception: pass
    for enc in [k.encode(), bytes.fromhex(k[:len(k)//2*2]) if all(c in '0123456789abcdef' for c in k.lower()) else k.encode()]:
        for alg in ['md5','sha1','sha224','sha256','sha384','sha512','blake2s','blake2b']:
            dig=getattr(hashlib,alg)(enc).digest()
            for n in [4,8,16,32]:
                outs.append((f'{alg}_be{n}', int.from_bytes(dig[:n], 'big')))
                outs.append((f'{alg}_le{n}', int.from_bytes(dig[:n], 'little')))
    return outs

def score(s):
    sc=sum(c.isalnum() for c in s)
    sc+=5*any(c in '_{}-' for c in s)
    sc-=max(0,len(s)-len(set(s)))
    # prefer mixed but not too weird
    sc+=3*(any(c.islower() for c in s) and any(c.isdigit() for c in s))
    return sc

cands=[]
for key in keys:
  # direct encodings/windows
  raw=key.encode()
  variants=[]
  variants += [key, key[:16], key[-16:]]
  for enc in [base64.b64encode(raw).decode(), base64.urlsafe_b64encode(raw).decode().rstrip('='), binascii.hexlify(raw).decode()]:
      variants += [enc, enc[:16], enc[-16:]]
  for v in variants:
      if len(v)==16 and all(32<=ord(c)<=126 for c in v): cands.append((score(v),'direct',key,v))
  # random choices
  for stype,seed in seed_ints(key):
      rng=random.Random(seed)
      for aname,abc in alphabets.items():
          for method in ['choice','sample','randrange_mod','shuffle_prefix']:
              rr=random.Random(seed)
              if method=='choice': s=''.join(rr.choice(abc) for _ in range(16))
              elif method=='sample' and len(abc)>=16: s=''.join(rr.sample(abc,16))
              elif method=='randrange_mod': s=''.join(abc[rr.randrange(0,10**9)%len(abc)] for _ in range(16))
              elif method=='shuffle_prefix':
                  arr=list(abc); rr.shuffle(arr); s=''.join(arr[:16])
              else: continue
              cands.append((score(s),f'{stype}/{aname}/{method}',key,s))
# unique
cands.sort(reverse=True)
seen=set(); out=[]
for c in cands:
    s=c[-1]
    if s in seen: continue
    seen.add(s); out.append(c)
    if len(out)>=300: break
for c in out[:150]:
    print(f'score={c[0]:3d} src={c[1]:45s} key={c[2][:20]:20s} s={c[3]!r}')
Path(OUT:=('/home/light/Workspace/CTF/CTF_Da_Nang_2026/Reverse/Reverse_Challenge_12/solver/d19f_0ad372/reanalysis_v3/prng_password_candidates_top.txt')).write_text('\n'.join(f'score={c[0]} src={c[1]} key={c[2]} s={c[3]!r}' for c in out)+'\n')
