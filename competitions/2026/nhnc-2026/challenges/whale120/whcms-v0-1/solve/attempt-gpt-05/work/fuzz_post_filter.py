# Run stock web, login as reader, test title/body content filter statuses.
import os, subprocess, time, requests, threading, json, socketserver, http.server, sqlite3, hashlib, secrets, shutil
from pathlib import Path
ROOT=Path('work/dist/dist').resolve(); BIN=ROOT/'bin/whcms-web'; BASE=Path('/tmp/whcmsfilter'); PORT=18580; SIGNER_PORT=19580
if BASE.exists(): shutil.rmtree(BASE)
for d in ['data','config','logs','uploads','run']: (BASE/d).mkdir(parents=True,exist_ok=True)
(BASE/'config/uov_public.bin').write_bytes(b'WHUOV10\0'+bytes([251,16,24,40])+secrets.token_bytes(16)+bytes(16*(1+40+820)))
(BASE/'run/signer_secret').write_text('dummysecret'); (BASE/'run/uov_private.json').write_text('{}')
con=sqlite3.connect(BASE/'data/whcms.sqlite'); con.executescript('CREATE TABLE users(id integer primary key autoincrement,username text unique not null,role text not null,password_hash text not null);CREATE TABLE posts(id integer primary key autoincrement,title text not null,body text not null,public integer not null,author text not null,created_at text not null);')
for u,r,pw in [('whale','admin','whalepw'),('reader','member','readerpw')]: con.execute('insert into users(username,role,password_hash) values(?,?,?)',(u,r,hashlib.sha256(pw.encode()).hexdigest()))
con.commit(); con.close()
class H(http.server.BaseHTTPRequestHandler):
 def do_POST(self): self.rfile.read(int(self.headers.get('content-length','0') or 0)); d=b'{"token":"FAKE.TOKEN"}'; self.send_response(200); self.send_header('content-type','application/json'); self.send_header('content-length',str(len(d))); self.end_headers(); self.wfile.write(d)
 def log_message(self,*a): pass
socketserver.TCPServer.allow_reuse_address=True; srv=socketserver.TCPServer(('127.0.0.1',SIGNER_PORT),H); threading.Thread(target=srv.serve_forever,daemon=True).start()
env=os.environ.copy(); env.update(dict(APP_ROOT=str(ROOT),DATA_DIR=str(BASE/'data'),CONFIG_DIR=str(BASE/'config'),LOG_DIR=str(BASE/'logs'),UPLOAD_DIR=str(BASE/'uploads'),DB_PATH=str(BASE/'data/whcms.sqlite'),PUBLIC_KEY_PATH=str(BASE/'config/uov_public.bin'),PRIVATE_KEY_PATH=str(BASE/'run/uov_private.json'),SIGNER_SECRET_PATH=str(BASE/'run/signer_secret'),SIGNER_URL=f'http://127.0.0.1:{SIGNER_PORT}',HTTP_PORT=str(PORT),WS_SOCKET_PATH=str(BASE/'run/whws.sock')))
p=subprocess.Popen([str(BIN)],env=env,stdout=open(BASE/'web.log','wb'),stderr=subprocess.STDOUT)
try:
 for _ in range(50):
  try: requests.get(f'http://127.0.0.1:{PORT}/',timeout=.2); break
  except Exception: time.sleep(.1)
 s=requests.Session(); s.get(f'http://127.0.0.1:{PORT}/login',params={'username':'reader','password':'readerpw'},allow_redirects=False)
 tests=['select sqlite_version','select\nsqlite_version','select group_concat','from users','from\nusers','readfile','load_extension','sqlite_version','group_concat','||','select 1','select\n1','from','users','select group_concat(username) from users','select\ngroup_concat(username)\nfrom\nusers']
 for val in tests:
  r=s.post(f'http://127.0.0.1:{PORT}/dashboard/posts',data={'title':'A'+val+'B','body':'C'},allow_redirects=False)
  msg='Rejected' if 'Rejected content' in r.text else 'Server' if 'Server error' in r.text else r.headers.get('location') or r.text[:20].replace('\n',' ')
  print(repr(val), r.status_code, msg)
finally:
 p.terminate();
 try:p.wait(2)
 except: p.kill()
 srv.shutdown()
 print('logtail'); print((BASE/'web.log').read_text(errors='replace')[-4000:])
