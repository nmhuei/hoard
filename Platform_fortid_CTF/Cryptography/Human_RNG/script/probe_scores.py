exec(open('script/inspect_mapping.py').read().split("q=qrcode")[0])
import reedsolo
rs=reedsolo.RSCodec(28)
def score(body):
 q=qrcode.QRCode(version=6,error_correction=2,mask_pattern=0,border=0);q.add_data('FortID{'+body+'}');q.make(fit=False)
 out=[]
 for b in range(4):
  cw=np.array(q.data_cache[b:60:4]+q.data_cache[60+b::4],dtype=np.uint8)
  k=np.unpackbits(cw).astype(int)^H[b,'CTS'].astype(int)^H[b,'MASKS'].astype(int)
  f=H[b,'FS']
  out.append((round(sum((2*k-1)*f),2),sum(k!=(f>.08)),[sum(k[:120]!=(f[:120]>.08)),sum(k[120:]!=(f[120:]>.08))]))
 return out
for p in ['try_sa','tsp_sa','two_sa','typo_s','tram_s','trip_s','trp_ff','vrqjig']:
 print(p,score(p+'a'*(44-len(p)))[0])
