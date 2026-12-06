from pathlib import Path
src=Path('work/dist/dist/bin/whcms-web')
out=Path('work/whcms-web-printbytecode')
b=bytearray(src.read_bytes())
start=b.find(b'// /////////////////////////////////////////////////////////////////\n// ENTRYPOINT')
end=b.find(b'// set ENTRYPOINT here because', start)
print(start,end,end-start)
inj=b"require('v8').setFlagsFromString('--print-bytecode --print-bytecode-filter=a6_*');\n"
if len(inj)>end-start: raise SystemExit((len(inj), end-start))
b[start:start+len(inj)]=inj
b[start+len(inj):end]=b' '*(end-start-len(inj))
out.write_bytes(b)
out.chmod(0o755)
print('wrote',out,len(inj))
