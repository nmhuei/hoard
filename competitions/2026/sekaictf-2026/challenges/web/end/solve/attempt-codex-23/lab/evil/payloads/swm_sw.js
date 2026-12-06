// SW: intercept cross-origin media requests to the api.
// First chunk -> synthesize 206 claiming a LARGER total, forcing the media element
// to issue a SECOND range request which we pass through to the real api.
// The api's 206(match) vs 416(nomatch) then differs in how the media element/SW behaves.
self.addEventListener('install', e => self.skipWaiting());
self.addEventListener('activate', e => e.waitUntil(self.clients.claim()));
function post(m){ self.clients.matchAll({includeUncontrolled:true}).then(cs=>cs.forEach(c=>c.postMessage(m))); }
self.addEventListener('fetch', e => {
  let u; try{ u=new URL(e.request.url); }catch(_){ return; }
  if (u.hostname!=='api') return;
  const range = e.request.headers.get('range') || '';
  const tag = u.searchParams.get('t')||'?';
  post({type:'FETCH', tag, range});
  if (!range || /^bytes=0-$/.test(range) || /^bytes=0-0$/.test(range)) {
    // synth first chunk: claim total=40, deliver bytes 0-19
    const body = new Uint8Array(20).fill(0x41);
    e.respondWith(new Response(body, {status:206, headers:{
      'Content-Type':'audio/mpeg','Accept-Ranges':'bytes',
      'Content-Range':'bytes 0-19/40','Content-Length':'20'
    }}));
  } else {
    // subsequent range -> pass through to REAL api so its 206/416 reaches the element
    e.respondWith(
      fetch(e.request.url, {mode:'no-cors', headers:{Range: range}})
        .then(r=>{ post({type:'PASS', tag, range, rtype:r.type, status:r.status}); return r; })
        .catch(err=>{ post({type:'PASSERR', tag, range, err:String(err).slice(0,40)}); return new Response('',{status:500}); })
    );
  }
});
