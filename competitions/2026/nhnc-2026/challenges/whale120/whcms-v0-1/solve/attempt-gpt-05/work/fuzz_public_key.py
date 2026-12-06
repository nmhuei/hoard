# Probe /public-key route behavior with dummy runtime.
import os,subprocess,time,requests,threading,socketserver,http.server,json,sqlite3,hashlib,secrets,shutil
from pathlib import Path
ROOT=Path('work/dist/dist').resolve(); BASE=Path('/tmp/whcmspub'); PORT=18680; SIGNER_PORT=19680
if BASE.exists(): shutil.rmtree(BASE)
for d in ['data','config','logs','uploads','run']: (BASE/d).mkdir(parents=True,exist_ok=True)
(BASE/'config/uov_public.bin').write_bytes(b'PUBKEYTEST')
(BASE/'config/other.txt').write_text('OTHERFILE')
(BASE/'run/signer_secret').write_text('SECRETVAL')
(BASE/'run/uov_private.json').write_text('{}')
con=sqlite3.connect(BASE/'data/whcms.sqlite'); con.executescript('CREATE TABLE users(id integer primary key autoincrement,username text unique not null,role text not null,password_hash text not null);CREATE TABLE posts(id integer primary key autoincrement,title text not null,body text not null,public integer not null,author text not null,created_at text not null);'); con.commit(); con.close()
class H(http.server.BaseHTTPRequestHandler):
 def do_POST(self): self.rfile.read(int(self.headers.get('content-length','0') or 0)); d=b'{"token":"FAKE"}'; self.send_response(200); self.send_header('content-length',str(len(d))); self.end_headers(); self.wfile.write(d)
 def log_message(self,*a): pass
socketserver.TCPServer.allow_reuse_address=True; srv=socketserver.TCPServer(('127.0.0.1',SIGNER_PORT),H); threading.Thread(target=srv.serve_forever,daemon=True).start()
env=os.environ.copy(); env.update(dict(APP_ROOT=str(ROOT),DATA_DIR=str(BASE/'data'),CONFIG_DIR=str(BASE/'config'),LOG_DIR=str(BASE/'logs'),UPLOAD_DIR=str(BASE/'uploads'),DB_PATH=str(BASE/'data/whcms.sqlite'),PUBLIC_KEY_PATH=str(BASE/'config/uov_public.bin'),PRIVATE_KEY_PATH=str(BASE/'run/uov_private.json'),SIGNER_SECRET_PATH=str(BASE/'run/signer_secret'),SIGNER_URL=f'http://127.0.0.1:{SIGNER_PORT}',HTTP_PORT=str(PORT),WS_SOCKET_PATH=str(BASE/'run/whws.sock')))
p=subprocess.Popen([str(ROOT/'bin/whcms-web')],env=env,stdout=open(BASE/'web.log','wb'),stderr=subprocess.STDOUT)
try:
 for _ in range(60):
  try: requests.get(f'http://127.0.0.1:{PORT}/',timeout=.2); break
  except Exception: time.sleep(.1)
 paths=['/public-key','/public-key?path=/tmp/whcmspub/run/signer_secret','/public-key?file=../run/signer_secret','/public-key/..%2frun%2fsigner_secret','/public-key%2f..%2frun%2fsigner_secret','/public-key/../run/signer_secret','/public-key?x=1']
 for path in paths:
  for m in ['GET','POST','HEAD']:
   r=requests.request(m,f'http://127.0.0.1:{PORT}{path}',allow_redirects=False)
   print(m,path,r.status_code,r.headers.get('content-type'),r.headers.get('content-length'),repr(r.content[:80]))
finally:
 p.terminate();
 try:p.wait(2)
 except: p.kill()
 srv.shutdown(); print((BASE/'web.log').read_text(errors='replace'))
