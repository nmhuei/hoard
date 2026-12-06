#!/usr/bin/env python3
import json, os, sys, time, urllib.request
try:
    import websocket
except Exception as e:
    print('NO_WEBSOCKET', repr(e)); sys.exit(2)

def send(ws, method, params=None):
    send.i += 1
    ws.send(json.dumps({'id': send.i, 'method': method, 'params': params or {}}))
    while True:
        msg=json.loads(ws.recv())
        if msg.get('id') == send.i:
            return msg
send.i=0
expr = sys.argv[1]
pages=json.load(urllib.request.urlopen('http://127.0.0.1:9222/json/list'))
wsurl=pages[0]['webSocketDebuggerUrl']
ws=websocket.create_connection(wsurl, timeout=5)
send(ws,'Runtime.enable')
res=send(ws,'Runtime.evaluate',{'expression':expr,'awaitPromise':True,'returnByValue':True})
print(json.dumps(res, indent=2)[:20000])
