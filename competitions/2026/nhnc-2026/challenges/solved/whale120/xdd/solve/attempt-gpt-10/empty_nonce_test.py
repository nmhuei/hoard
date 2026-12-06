from http.server import BaseHTTPRequestHandler,HTTPServer
import threading, subprocess, tempfile, os, time
hits=[]
class H(BaseHTTPRequestHandler):
 def do_GET(self):
  if self.path.startswith('/hit'):
   hits.append(self.path); self.send_response(204); self.end_headers(); return
  self.send_response(200)
  self.send_header('Content-Security-Policy', "default-src 'none'; script-src 'nonce-'; connect-src 'self'")
  self.send_header('Content-Type','text/html')
  self.end_headers()
  self.wfile.write(b"<script nonce=''>fetch('/hit')</script>")
 def log_message(self,*a): pass
srv=HTTPServer(('127.0.0.1',18123),H); threading.Thread(target=srv.serve_forever,daemon=True).start()
prof=tempfile.mkdtemp()
subprocess.run(['timeout','5s','chromium','--headless=new','--disable-gpu','--no-sandbox','--user-data-dir='+prof,'http://127.0.0.1:18123/'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=7,check=False)
print('hits',hits)
