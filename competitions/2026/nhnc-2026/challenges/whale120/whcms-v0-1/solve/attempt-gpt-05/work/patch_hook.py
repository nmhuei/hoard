from pathlib import Path
src=Path('work/dist/dist/bin/whcms-web')
out=Path('work/whcms-web-hook')
b=bytearray(src.read_bytes())
start=b.find(b'// /////////////////////////////////////////////////////////////////\n// ENTRYPOINT')
end=b.find(b'// set ENTRYPOINT here because', start)
assert start>=0 and end>start
hook=Path('work/hook_runtime.js').resolve().as_posix()
inj=("require(%r);\n" % hook).encode()
print('range',start,end,end-start,'inj',inj,len(inj))
assert len(inj)<=end-start
b[start:start+len(inj)]=inj
b[start+len(inj):end]=b' '*(end-start-len(inj))
out.write_bytes(b); out.chmod(0o755)
print('wrote',out)
