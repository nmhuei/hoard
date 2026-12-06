import os, subprocess, time, requests, threading, json, socketserver, http.server, sqlite3, hashlib, secrets, shutil, base64
from pathlib import Path

ROOT = Path('work/dist/dist').resolve()
BIN = Path('work/whcms-web-hook2').resolve()
BASE = Path('/tmp/whcmsdummy')
PORT = 18180
SIGNER_PORT = 19180
HOOK_LOG = BASE/'hook.log'

def setup_runtime():
    if BASE.exists():
        shutil.rmtree(BASE)
    for d in ['data','config','logs','uploads','run']:
        (BASE/d).mkdir(parents=True, exist_ok=True)
    pub = b'WHUOV10\0' + bytes([251,16,24,40]) + secrets.token_bytes(16) + bytes(16*(1+40+820))
    (BASE/'config/uov_public.bin').write_bytes(pub)
    (BASE/'run/signer_secret').write_text('dummysecret')
    (BASE/'run/uov_private.json').write_text('{}')
    con=sqlite3.connect(BASE/'data/whcms.sqlite')
    con.executescript('''
CREATE TABLE users (id INTEGER PRIMARY KEY AUTOINCREMENT, username TEXT UNIQUE NOT NULL, role TEXT NOT NULL, password_hash TEXT NOT NULL);
CREATE TABLE posts (id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT NOT NULL, body TEXT NOT NULL, public INTEGER NOT NULL, author TEXT NOT NULL, created_at TEXT NOT NULL);
''')
    for u,r,pw in [('whale','admin','whalepw'),('reader','member','readerpw')]:
        con.execute('insert into users(username,role,password_hash) values(?,?,?)',(u,r,hashlib.sha256(pw.encode()).hexdigest()))
    con.execute("insert into posts(title,body,public,author,created_at) values(?,?,?,?,datetime('now'))",('Public hello','hello world',1,'whale'))
    con.execute("insert into posts(title,body,public,author,created_at) values(?,?,?,?,datetime('now'))",('Secret admin','secret body',0,'whale'))
    con.commit(); con.close()

class H(http.server.BaseHTTPRequestHandler):
    def do_POST(self):
        n=int(self.headers.get('content-length','0') or 0); body=self.rfile.read(n)
        print('FAKESIGNER', self.path, dict(self.headers), body, flush=True)
        data=json.dumps({'token':'FAKE.TOKEN'}).encode()
        self.send_response(200); self.send_header('content-type','application/json'); self.send_header('content-length',str(len(data))); self.end_headers(); self.wfile.write(data)
    def log_message(self,*a): pass

def png_bytes():
    return base64.b64decode('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8z8BQDwAFgwJ/lw9m4wAAAABJRU5ErkJggg==')

def main():
    setup_runtime()
    socketserver.TCPServer.allow_reuse_address=True
    srv=socketserver.TCPServer(('127.0.0.1', SIGNER_PORT), H)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    env=os.environ.copy(); env.update(dict(
        APP_ROOT=str(ROOT), DATA_DIR=str(BASE/'data'), CONFIG_DIR=str(BASE/'config'), LOG_DIR=str(BASE/'logs'),
        UPLOAD_DIR=str(BASE/'uploads'), DB_PATH=str(BASE/'data/whcms.sqlite'), PUBLIC_KEY_PATH=str(BASE/'config/uov_public.bin'),
        PRIVATE_KEY_PATH=str(BASE/'run/uov_private.json'), SIGNER_SECRET_PATH=str(BASE/'run/signer_secret'),
        SIGNER_URL=f'http://127.0.0.1:{SIGNER_PORT}', HTTP_PORT=str(PORT), SIGNER_PORT=str(SIGNER_PORT),
        WS_SOCKET_PATH=str(BASE/'run/whws.sock'), WHCMS_HOOK_LOG=str(HOOK_LOG)))
    web_log=open(BASE/'web.log','wb')
    p=subprocess.Popen([str(BIN)], env=env, stdout=web_log, stderr=subprocess.STDOUT)
    try:
        for _ in range(80):
            try:
                requests.get(f'http://127.0.0.1:{PORT}/', timeout=0.25); break
            except Exception: time.sleep(0.1)
        tests=[('GET','/'),('GET','/login'),('GET','/dashboard'),('GET','/assets/realtime.js'),('GET','/post/1'),('GET','/posts/1'),('GET','/public/1')]
        for m,path in tests:
            try:
                r=requests.request(m,f'http://127.0.0.1:{PORT}{path}',allow_redirects=False,timeout=2)
                print('REQ',m,path,r.status_code,r.headers.get('location'),r.text[:80].replace('\n',' '))
            except Exception as e: print('ERR',m,path,e)
        sessions={}
        for user,pw in [('reader','readerpw'),('whale','whalepw')]:
            s=requests.Session(); sessions[user]=s
            r=s.get(f'http://127.0.0.1:{PORT}/login',params={'username':user,'password':pw},allow_redirects=False,timeout=3)
            print('LOGIN',user,r.status_code,r.headers.get('location'),s.cookies.get_dict())
            for url in ['/dashboard','/dashboard?username=whale&role=admin','/dashboard?role=admin','/sign-token','/token']:
                try:
                    rr=s.get(f'http://127.0.0.1:{PORT}{url}',allow_redirects=False,timeout=4)
                    print('AUTHGET',user,url,rr.status_code,rr.headers.get('location'),rr.text[:80].replace('\n',' '))
                except Exception as e: print('AUTHGETERR',user,url,e)
            for data in [ {'title':'T','body':'B'}, {'title':'T','body':'B','public':'1'}, {'title':'T','body':'B','author':'whale','role':'admin'}, {'title':'T','body':'B','__proto__[role]':'admin'} ]:
                try:
                    rr=s.post(f'http://127.0.0.1:{PORT}/dashboard/posts',data=data,allow_redirects=False,timeout=4)
                    print('POSTS',user,data,rr.status_code,rr.headers.get('location'),rr.text[:80].replace('\n',' '))
                except Exception as e: print('POSTSERR',user,e)
            for fieldval in ['profile','whale','../whale','x;id>OWNED;.png','a/b','http://127.0.0.1:%d/sign-token'%SIGNER_PORT]:
                try:
                    rr=s.post(f'http://127.0.0.1:{PORT}/upload',data={'username':fieldval},files={'image':('a.png',png_bytes(),'image/png')},allow_redirects=False,timeout=5)
                    print('UPLOAD',user,fieldval,rr.status_code,rr.headers.get('location'),rr.text[:80].replace('\n',' '))
                except Exception as e: print('UPLOADERR',user,fieldval,e)
        print('UPLOADTREE')
        for dp,dirs,files in os.walk(BASE/'uploads'):
            print(dp, dirs, files)
        print('DB rows')
        con=sqlite3.connect(BASE/'data/whcms.sqlite')
        for t in ['users','posts']:
            print(t, list(con.execute(f'select * from {t}')))
        con.close()
    finally:
        p.terminate()
        try: p.wait(timeout=3)
        except subprocess.TimeoutExpired: p.kill()
        srv.shutdown(); web_log.close()
        print('\n=== HOOK LOG ===')
        if HOOK_LOG.exists(): print(HOOK_LOG.read_text(errors='replace')[:40000])
        print('\n=== WEB LOG ===')
        print((BASE/'web.log').read_text(errors='replace')[:12000])

if __name__=='__main__': main()
