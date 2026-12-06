from pathlib import Path
src=Path('work/dist/dist/bin/whcms-web')
out=Path('work/whcms-web-hook2')
b=bytearray(src.read_bytes())
needle=b"// /////////////////////////////////////////////////////////////////\n// PATCH CHILD_PROCESS /////////////////////////////////////////////\n// /////////////////////////////////////////////////////////////////"
start=b.find(needle)
assert start>=0, start
end=start+len(needle)
hook=Path('work/hook_runtime.js').resolve().as_posix()
inj=("Module._load(%r,null,true);\n" % hook).encode()
print('range',start,end,end-start,'inj',len(inj),inj)
assert len(inj)<=end-start
b[start:start+len(inj)]=inj
b[start+len(inj):end]=b' '*(end-start-len(inj))
out.write_bytes(b); out.chmod(0o755)
print('wrote',out)
