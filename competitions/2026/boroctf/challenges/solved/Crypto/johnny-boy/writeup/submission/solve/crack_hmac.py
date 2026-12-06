import struct, sys, hashlib, hmac, glob, os
from multiprocessing import Pool, cpu_count, Array

SALT_LEN = {1:8, 2:12, 3:16}
KEY_LEN  = {1:16, 2:24, 3:32}

def parse(path):
    data = open(path,'rb').read()
    csize = struct.unpack('<I', data[18:22])[0]
    fnlen = struct.unpack('<H', data[26:28])[0]
    eflen = struct.unpack('<H', data[28:30])[0]
    off = 30
    fname = data[off:off+fnlen].decode(); off+=fnlen
    extra = data[off:off+eflen]; off+=eflen
    i=0; strength=None
    while i < len(extra):
        hid = struct.unpack('<H', extra[i:i+2])[0]
        hsz = struct.unpack('<H', extra[i+2:i+4])[0]
        body = extra[i+4:i+4+hsz]
        if hid==0x9901:
            strength = body[4]
        i += 4+hsz
    sl = SALT_LEN[strength]
    salt = data[off:off+sl]
    pv = data[off+sl:off+sl+2]
    enc_len = csize - sl - 2 - 10
    enc = data[off+sl+2:off+sl+2+enc_len]
    auth = data[off+sl+2+enc_len:off+sl+2+enc_len+10]
    return os.path.basename(path), strength, salt, pv, enc, auth

TARGETS = []
def init(t, f):
    global TARGETS, FOUND
    TARGETS=t; FOUND=f

def check_chunk(chunk):
    out=[]
    for pw in chunk:
        for idx,(label,strength,salt,pv,enc,auth) in enumerate(TARGETS):
            if FOUND[idx]: continue
            kl=KEY_LEN[strength]
            dk=hashlib.pbkdf2_hmac('sha1',pw,salt,1000,2*kl+2)
            if dk[2*kl:2*kl+2]!=pv: continue
            aes_key=dk[:kl]; mac_key=dk[kl:2*kl]
            mac=hmac.new(mac_key,enc,hashlib.sha1).digest()[:10]
            if mac==auth:
                out.append((label,pw))
    return out

if __name__=='__main__':
    paths=sorted(glob.glob(sys.argv[1])); wl=sys.argv[2]
    targets=[parse(p) for p in paths]
    found=Array('b',[0]*len(targets))
    with open(wl,'rb') as f:
        words=[l.rstrip(b'\r\n') for l in f]
    chunks=[words[i:i+2000] for i in range(0,len(words),2000)]
    results={}
    with Pool(cpu_count(),initializer=init,initargs=(targets,found)) as pool:
        for res in pool.imap_unordered(check_chunk,chunks):
            for label,pw in res:
                if label not in results:
                    results[label]=pw
                    print("FOUND",label,repr(pw),flush=True)
                    idx=[t[0] for t in targets].index(label); found[idx]=1
            if all(found):
                pool.terminate(); break
    for t in targets:
        if t[0] not in results: print("NOT FOUND",t[0],flush=True)
