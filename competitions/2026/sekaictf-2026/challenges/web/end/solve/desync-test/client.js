// Raw TCP: send a request to /blank, dump exact bytes the server emits.
// Then send a SECOND pipelined request on the same connection and see whether
// its "response" is actually our smuggled body (=> desync confirmed).
const net = require('net')
const s = net.connect(3999, '127.0.0.1', () => {
  s.write(
    'GET /blank HTTP/1.1\r\nHost: x\r\nConnection: keep-alive\r\n\r\n' +
    'GET /second HTTP/1.1\r\nHost: x\r\nConnection: close\r\n\r\n'
  )
})
let buf = Buffer.alloc(0)
s.on('data', d => { buf = Buffer.concat([buf, d]) })
s.on('close', () => {
  console.log('=== RAW BYTES ON WIRE (' + buf.length + ') ===')
  console.log(JSON.stringify(buf.toString('latin1')))
  console.log('=== READABLE ===')
  process.stdout.write(buf.toString('latin1').replace(/\r/g, '\\r').replace(/\n/g, '\\n\n'))
})
s.on('error', e => console.log('ERR', e.message))
