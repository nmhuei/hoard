import os, subprocess, time, requests, socket, json
base='/tmp/whcmsdummy'; root=os.path.abspath('work/dist/dist'); port=18080
log=open('/tmp/whcmsdummy/web2.log','wb')
env=os.environ.copy(); env.update(dict(APP_ROOT=root, DATA_DIR=base+'/data', CONFIG_DIR=base+'/config', LOG_DIR=base+'/logs', UPLOAD_DIR=base+'/uploads', DB_PATH=base+'/data/whcms.sqlite', PUBLIC_KEY_PATH=base+'/config/uov_public.bin', PRIVATE_KEY_PATH=base+'/run/uov_private.json', SIGNER_SECRET_PATH=base+'/run/signer_secret', SIGNER_URL='http://127.0.0.1:19100', HTTP_PORT=str(port), SIGNER_PORT='19100', WS_SOCKET_PATH=base+'/run/whws.sock'))
p=subprocess.Popen([root+'/bin/whcms-web'], env=env, stdout=log, stderr=subprocess.STDOUT)
for _ in range(50):
    try: requests.get(f'http://127.0.0.1:{port}/', timeout=0.2); break
    except Exception: time.sleep(0.1)
for user,pw in [('whale','whalepw'),('reader','readerpw')]:
 s=requests.Session()
 r=s.get(f'http://127.0.0.1:{port}/login',params={'username':user,'password':pw},allow_redirects=False)
 print('\nLOGIN',user,r.status_code,r.headers.get('set-cookie'),r.headers.get('location'),s.cookies.get_dict())
 for path in ['/dashboard','/upload','/post/2','/post/1','/login','/token','/realtime','/ws','/api/realtime','/api/token','/sign']:
  for method in ['GET','POST']:
   kwargs={}
   if path=='/upload' and method=='POST':
    kwargs['files']={'file':('a.png',b'PNG','image/png')}; kwargs['data']={'folder':'x.png'}
   rr=s.request(method,f'http://127.0.0.1:{port}{path}',allow_redirects=False,timeout=3,**kwargs)
   print(method,path,rr.status_code,rr.headers.get('location'),rr.headers.get('set-cookie'),rr.headers.get('content-type'),rr.text[:200].replace('\n',' '))
p.terminate(); p.wait(timeout=3)
