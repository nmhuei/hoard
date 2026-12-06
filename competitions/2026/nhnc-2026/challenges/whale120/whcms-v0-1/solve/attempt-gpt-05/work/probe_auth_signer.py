import os, subprocess, time, requests, threading, json, socketserver, http.server, traceback
base='/tmp/whcmsdummy'; root=os.path.abspath('work/dist/dist'); port=18080; signer_port=19100
class H(http.server.BaseHTTPRequestHandler):
    def do_POST(self):
        n=int(self.headers.get('content-length','0') or 0); body=self.rfile.read(n)
        print('FAKESIGNER POST',self.path,dict(self.headers),body)
        resp={'token':'FAKE.TOKEN'}
        data=json.dumps(resp).encode()
        self.send_response(200); self.send_header('content-type','application/json'); self.send_header('content-length',str(len(data))); self.end_headers(); self.wfile.write(data)
    def log_message(self,*a): pass
srv=socketserver.TCPServer(('127.0.0.1',signer_port),H)
th=threading.Thread(target=srv.serve_forever,daemon=True); th.start()
log=open('/tmp/whcmsdummy/web3.log','wb')
env=os.environ.copy(); env.update(dict(APP_ROOT=root, DATA_DIR=base+'/data', CONFIG_DIR=base+'/config', LOG_DIR=base+'/logs', UPLOAD_DIR=base+'/uploads', DB_PATH=base+'/data/whcms.sqlite', PUBLIC_KEY_PATH=base+'/config/uov_public.bin', PRIVATE_KEY_PATH=base+'/run/uov_private.json', SIGNER_SECRET_PATH=base+'/run/signer_secret', SIGNER_URL=f'http://127.0.0.1:{signer_port}', HTTP_PORT=str(port), SIGNER_PORT=str(signer_port), WS_SOCKET_PATH=base+'/run/whws.sock'))
p=subprocess.Popen([root+'/bin/whcms-web'], env=env, stdout=log, stderr=subprocess.STDOUT)
for _ in range(50):
    try: requests.get(f'http://127.0.0.1:{port}/', timeout=0.2); break
    except Exception: time.sleep(0.1)
for user,pw in [('whale','whalepw'),('reader','readerpw')]:
 s=requests.Session()
 r=s.get(f'http://127.0.0.1:{port}/login',params={'username':user,'password':pw},allow_redirects=False)
 print('\nLOGIN',user,r.status_code,r.headers.get('set-cookie'),r.headers.get('location'),s.cookies.get_dict())
 r=s.get(f'http://127.0.0.1:{port}/dashboard',allow_redirects=False)
 print('DASH',r.status_code,r.headers.get('content-type'),r.text[:2000])
 # find forms/inputs/scripts
 import re
 print('forms', re.findall(r'<form[^>]*>|<input[^>]*>|<script[^>]*>|<button[^>]*>',r.text))
 # try upload field names
 for fname in ['file','media','image','photo','upload','avatar','media[]']:
  rr=s.post(f'http://127.0.0.1:{port}/upload',data={'folder':'x.png','name':'x.png'},files={fname:('a.png',b'\x89PNG\r\n\x1a\n'+b'A'*20,'image/png')},allow_redirects=False)
  print('UPLOAD field',fname,rr.status_code,rr.headers.get('location'),rr.text[:100].replace('\n',' '))
 print('uploads tree')
 for dirpath,dirs,files in os.walk(base+'/uploads'):
  print(dirpath,dirs,files)
print('\nLOG'); log.close(); print(open('/tmp/whcmsdummy/web3.log','rb').read().decode(errors='replace')[:4000])
p.terminate(); p.wait(timeout=3); srv.shutdown()
