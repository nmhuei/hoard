import os, subprocess, time, requests, socket, sys, signal, threading, json, hashlib, sqlite3, secrets
base='/tmp/whcmsdummy'
root=os.path.abspath('work/dist/dist')
# runtime already exists from make_dummy_runtime; ensure signer fake maybe no
port=18080
log=open('/tmp/whcmsdummy/web.log','wb')
env=os.environ.copy(); env.update(dict(APP_ROOT=root, DATA_DIR=base+'/data', CONFIG_DIR=base+'/config', LOG_DIR=base+'/logs', UPLOAD_DIR=base+'/uploads', DB_PATH=base+'/data/whcms.sqlite', PUBLIC_KEY_PATH=base+'/config/uov_public.bin', PRIVATE_KEY_PATH=base+'/run/uov_private.json', SIGNER_SECRET_PATH=base+'/run/signer_secret', SIGNER_URL='http://127.0.0.1:19100', HTTP_PORT=str(port), SIGNER_PORT='19100', WS_SOCKET_PATH=base+'/run/whws.sock'))
p=subprocess.Popen([root+'/bin/whcms-web'], env=env, stdout=log, stderr=subprocess.STDOUT)
for _ in range(50):
    try:
        requests.get(f'http://127.0.0.1:{port}/', timeout=0.2); break
    except Exception: time.sleep(0.1)
s=requests.Session()
print('index', s.get(f'http://127.0.0.1:{port}/').status_code)
paths=['/login','/logout','/admin','/dashboard','/upload','/uploads','/assets/style.css','/assets/realtime.js','/api','/api/me','/me','/profile','/settings','/token','/realtime-token','/ws-token','/sign-token','/post/1','/post/2','/new','/post/new','/admin/posts','/admin/upload','/avatar','/webhook','/import','/fetch','/proxy','/callback','/config']
for path in paths:
    for method in ['GET','POST']:
        try:
            r=s.request(method,f'http://127.0.0.1:{port}{path}',timeout=2,allow_redirects=False)
            hdr=' '.join(f'{k}:{v}' for k,v in r.headers.items() if k.lower() in ['location','set-cookie','content-type','content-length'])
            body=r.text[:120].replace('\n',' ')
            print(method,path,r.status_code,hdr,body)
        except Exception as e: print(method,path,'ERR',e)
# login tests
for username,password in [('whale','whalepw'),('reader','readerpw'),('whale','wrong')]:
    r=s.get(f'http://127.0.0.1:{port}/login',params={'username':username,'password':password},allow_redirects=False)
    print('login',username,password,r.status_code,r.headers.get('set-cookie'),r.headers.get('location'),r.text[:100])
    if r.headers.get('set-cookie'):
        print('cookies',s.cookies.get_dict())
        for path in paths:
            if path in ['/assets/style.css','/assets/realtime.js']: continue
            rr=s.get(f'http://127.0.0.1:{port}{path}',allow_redirects=False)
            print(' authGET',path,rr.status_code,rr.headers.get('location'),rr.headers.get('content-type'),rr.text[:120].replace('\n',' '))
        break
p.terminate(); p.wait(timeout=3)
