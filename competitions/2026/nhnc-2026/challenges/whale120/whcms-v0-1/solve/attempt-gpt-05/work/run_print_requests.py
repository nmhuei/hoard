import os,subprocess,time,requests,threading,socketserver,http.server,json,signal,sys
base='/tmp/whcmsdummy'; root=os.path.abspath('work/dist/dist'); port=18089; signer_port=19109
class H(http.server.BaseHTTPRequestHandler):
 def do_POST(self):
  body=self.rfile.read(int(self.headers.get('content-length','0') or 0)); print('FAKESIGNER',self.path,body,self.headers.get('x-whcms-internal'))
  data=b'{"token":"FAKE.TOKEN"}'; self.send_response(200); self.send_header('content-type','application/json'); self.send_header('content-length',str(len(data))); self.end_headers(); self.wfile.write(data)
 def log_message(self,*a): pass
srv=socketserver.TCPServer(('127.0.0.1',signer_port),H); threading.Thread(target=srv.serve_forever,daemon=True).start()
log=open('/tmp/whcmsdummy/bytecode_req.log','wb')
env=os.environ.copy(); env.update(dict(APP_ROOT=root,DATA_DIR=base+'/data',CONFIG_DIR=base+'/config',LOG_DIR=base+'/logs',UPLOAD_DIR=base+'/uploads',DB_PATH=base+'/data/whcms.sqlite',PUBLIC_KEY_PATH=base+'/config/uov_public.bin',PRIVATE_KEY_PATH=base+'/run/uov_private.json',SIGNER_SECRET_PATH=base+'/run/signer_secret',SIGNER_URL=f'http://127.0.0.1:{signer_port}',HTTP_PORT=str(port),SIGNER_PORT=str(signer_port),WS_SOCKET_PATH=base+'/run/whws.sock'))
p=subprocess.Popen(['work/whcms-web-printall'],env=env,stdout=log,stderr=subprocess.STDOUT)
for _ in range(100):
 try: requests.get(f'http://127.0.0.1:{port}/',timeout=.2); break
 except Exception: time.sleep(.1)
# send traffic
for user,pw in [('reader','readerpw'),('whale','whalepw')]:
 s=requests.Session()
 for path in ['/','/post/1','/login']:
  try: s.get(f'http://127.0.0.1:{port}{path}',timeout=2)
  except Exception as e: print(e)
 r=s.get(f'http://127.0.0.1:{port}/login',params={'username':user,'password':pw},allow_redirects=False,timeout=3)
 print('login',user,r.status_code,r.headers.get('set-cookie'))
 try: print('dash',s.get(f'http://127.0.0.1:{port}/dashboard',timeout=3).status_code)
 except Exception as e: print('dasherr',e)
 try: print('postnew',s.post(f'http://127.0.0.1:{port}/dashboard/posts',data={'title':'T','body':'B'},allow_redirects=False,timeout=3).status_code)
 except Exception as e: print('posterr',e)
 # upload a tiny real png bytes
 png=bytes.fromhex('89504e470d0a1a0a0000000d4948445200000001000000010802000000907753de0000000c49444154789c63606060000000040001f61738550000000049454e44ae426082')
 try: print('upload',s.post(f'http://127.0.0.1:{port}/upload',data={'username':'x.png'},files={'image':('a.png',png,'image/png')},allow_redirects=False,timeout=3).status_code)
 except Exception as e: print('uperr',e)
# unauth fuzz endpoints
for path in ['/dashboard','/upload','/dashboard/posts','/sign-token']:
 try: requests.post(f'http://127.0.0.1:{port}{path}',data={'a':'b'},timeout=2)
 except: pass
time.sleep(1)
p.terminate()
try: p.wait(timeout=2)
except: p.kill()
srv.shutdown(); log.close()
print('log bytes',os.path.getsize('/tmp/whcmsdummy/bytecode_req.log'))
