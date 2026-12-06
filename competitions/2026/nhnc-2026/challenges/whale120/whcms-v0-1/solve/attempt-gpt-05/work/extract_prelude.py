from pathlib import Path
b=Path('work/dist/dist/bin/whcms-web').read_bytes()
pre=b.find(b'(function(process, require, console, EXECPATH_FD',74000000)
vfs=b.find(b'{"0/1/2/3/4"',pre)
Path('work/pkg_prelude_web.js').write_bytes(b[pre:vfs])
print(pre,vfs,vfs-pre)
