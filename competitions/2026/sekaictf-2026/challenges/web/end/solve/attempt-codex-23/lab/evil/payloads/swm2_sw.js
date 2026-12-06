// Only synthesize the FIRST chunk (claim total=40). Let the SECOND range request
// go to the network so the api's real 206/416 reaches the media stack directly.
self.addEventListener('install', e => self.skipWaiting());
self.addEventListener('activate', e => e.waitUntil(self.clients.claim()));
function post(m){ self.clients.matchAll({includeUncontrolled:true}).then(cs=>cs.forEach(c=>c.postMessage(m))); }
self.addEventListener('fetch', e => {
  let u; try{ u=new URL(e.request.url); }catch(_){ return; }
  if (u.hostname!=='api') return;
  const range = e.request.headers.get('range') || '';
  const tag = u.searchParams.get('t')||'?';
  post({type:'FETCH', tag, range});
  if (!range || /^bytes=0-0?$/.test(range)) {
    const body = new Uint8Array(20).fill(0x41);
    e.respondWith(new Response(body, {status:206, headers:{
      'Content-Type':'audio/mpeg','Accept-Ranges':'bytes',
      'Content-Range':'bytes 0-19/40','Content-Length':'20'
    }}));
  }
  // else: DO NOT respondWith -> browser fetches the api directly (real 206/416)
});
