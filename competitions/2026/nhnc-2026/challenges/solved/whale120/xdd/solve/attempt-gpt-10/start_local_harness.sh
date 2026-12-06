#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
ROOT="$(cd ../.. && pwd)"
# Rebuild the tiny pointer helper and PHP-8.4 ABI-patched folio extension for this host.
gcc -shared -fPIC -o libptr.so ptr.c
python3 - <<'PY'
from pathlib import Path
import struct
src = Path('../../handout/dist.zip')
import zipfile
with zipfile.ZipFile(src) as z:
    data = bytearray(z.read('dist/app/ext/folio/prebuilt/folio.so'))
data = data.replace(b'API20230831,NTS', b'API20240924,NTS')
old = struct.pack('<I', 20230831)
new = struct.pack('<I', 20240924)
i = data.find(old)
if i != -1:
    data[i:i+4] = new
Path('folio_api_patched.so').write_bytes(data)
PY
# Recreate the local app copy if it is absent. The diagnostic files are kept in this attempt folder.
if [ ! -d localapp/public ] || [ ! -f localapp/public/view.php ]; then
  rm -rf .disttmp localapp
  mkdir -p .disttmp localapp
  unzip -q ../../handout/dist.zip -d .disttmp
  mkdir -p localapp
  cp -a .disttmp/dist/app/public localapp/public
  cp -a .disttmp/dist/app/src localapp/src
  rm -rf .disttmp
fi
cat > php.ini <<EOF
extension=$PWD/folio_api_patched.so
ffi.enable=1
expose_php=0
EOF
mkdir -p localrun
cat > apache-local.conf <<EOF
ServerRoot "$PWD/localrun"
PidFile "$PWD/localrun/apache.pid"
Listen 127.0.0.1:18080
ServerName 127.0.0.1
LoadModule mpm_prefork_module /usr/lib/apache2/modules/mod_mpm_prefork.so
LoadModule authz_core_module /usr/lib/apache2/modules/mod_authz_core.so
LoadModule authz_host_module /usr/lib/apache2/modules/mod_authz_host.so
LoadModule dir_module /usr/lib/apache2/modules/mod_dir.so
LoadModule mime_module /usr/lib/apache2/modules/mod_mime.so
LoadModule php_module /usr/lib/apache2/modules/libphp8.4.so
TypesConfig /etc/mime.types
PHPIniDir "$PWD"
DocumentRoot "$PWD/localapp/public"
<IfModule mpm_prefork_module>
StartServers 1
MinSpareServers 1
MaxSpareServers 1
MaxRequestWorkers 1
MaxConnectionsPerChild 0
</IfModule>
<Directory "$PWD/localapp/public">
  Options -Indexes
  AllowOverride None
  Require all granted
</Directory>
AddType application/x-httpd-php .php
DirectoryIndex index.php index.html
ErrorLog "$PWD/localrun/error.log"
CustomLog "$PWD/localrun/access.log" combined
EOF
if [ -f localrun/apache.pid ]; then
  kill "$(cat localrun/apache.pid)" 2>/dev/null || true
  rm -f localrun/apache.pid
fi
apache2 -f "$PWD/apache-local.conf" -k start
printf 'local harness: http://127.0.0.1:18080/\n'
