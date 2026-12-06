from pathlib import Path
src=Path('work/dist/dist/bin/whcms-web')
out=Path('work/whcms-web-hookexports')
b=bytearray(src.read_bytes())
needle=b"// /////////////////////////////////////////////////////////////////\n// PATCH CHILD_PROCESS /////////////////////////////////////////////\n// /////////////////////////////////////////////////////////////////"
start=b.find(needle); assert start>=0
hook=Path('work/hook_exports.js').resolve().as_posix()
inj=("Module._load(%r,null,true);\n"%hook).encode(); assert len(inj)<=len(needle)
b[start:start+len(inj)]=inj; b[start+len(inj):start+len(needle)]=b' '*(len(needle)-len(inj))
out.write_bytes(b); out.chmod(0o755); print('wrote',out,len(inj),len(needle))
