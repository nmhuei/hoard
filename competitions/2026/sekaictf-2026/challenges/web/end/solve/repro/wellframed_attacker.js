// Control test: well-framed image responses (dest=image, NOT blanked). Does Chrome reuse connections here?
const http = require('http')
const N = parseInt(process.env.N || '120', 10)
let tags = ''
for (let i = 0; i < N; i++) tags += `<img src="/view/expl/p?i=${i}">\n`
const START = `<!DOCTYPE html><html><body>${tags}</body></html>`
const GIF = Buffer.from('R0lGODlhAQABAAAAACwAAAAAAQABAAA=', 'base64') // 1x1 gif, well-framed

http.createServer((req, res) => {
  const u = new URL(req.url, 'http://x')
  if (u.pathname === '/start') { res.writeHead(200, { 'content-type': 'text/html' }); return res.end(START) }
  if (u.pathname === '/p') { res.writeHead(200, { 'content-type': 'image/gif', 'content-length': String(GIF.length) }); return res.end(GIF) }
  res.writeHead(404); res.end()
}).listen(4555, () => console.log('wellframed_attacker on :4555'))
