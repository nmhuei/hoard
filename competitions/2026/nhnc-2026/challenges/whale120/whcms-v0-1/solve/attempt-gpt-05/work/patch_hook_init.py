from pathlib import Path
for name in ['whcms-init','whcms-signer']:
 src=Path('work/dist/dist/bin')/name; out=Path('work')/(name+'-hook')
 b=bytearray(src.read_bytes()); needle=b"// /////////////////////////////////////////////////////////////////\n// PATCH CHILD_PROCESS /////////////////////////////////////////////\n// /////////////////////////////////////////////////////////////////"; start=b.find(needle); assert start>=0,(name,start)
 hook=Path('work/hook_init.js').resolve().as_posix(); inj=("Module._load(%r,null,true);\n"%hook).encode(); assert len(inj)<=len(needle)
 b[start:start+len(inj)]=inj; b[start+len(inj):start+len(needle)]=b' '*(len(needle)-len(inj)); out.write_bytes(b); out.chmod(0o755); print('wrote',out)
