const stored = new Map();
const log = o => fetch('/leak?' + new URLSearchParams({...o, t: Math.random()}), {mode:'no-cors'}).catch(()=>{});
self.addEventListener('install', e => e.waitUntil(self.skipWaiting()));
self.addEventListener('activate', e => e.waitUntil(self.clients.claim()));
self.addEventListener('fetch', e => {
  const u = new URL(e.request.url);
  if (u.pathname === '/mock.css' || u.pathname === '/mock.js' || u.pathname === '/mock-fetch') {
    const q = u.searchParams.get('q') || '';
    const res = stored.get(q);
    log({ev:'mock', q, path:u.pathname, has:String(!!res), mode:e.request.mode, dest:e.request.destination});
    e.respondWith(res ? res.clone() : new Response('missing', {status:404}));
    return;
  }
  if (u.pathname !== '/media') return;
  const q = u.searchParams.get('q') || '';
  const r = e.request.headers.get('range') || '';
  log({ev:'sw-fetch', q, range:r, mode:e.request.mode, dest:e.request.destination});
  if (!r || r === 'bytes=0-') {
    e.respondWith(new Response('A'.repeat(20), {status:206, headers:{'Content-Type':'video/mp4','Accept-Ranges':'bytes','Content-Range':'bytes 0-19/100'}}));
    return;
  }
  async function go() {
    try {
      const res = await fetch(e.request);
      stored.set(q, res.clone());
      log({ev:'stored', q, range:r, type:res.type, status:String(res.status), url:res.url});
      return res;
    } catch (err) {
      log({ev:'network-fetch-err', q, range:r, err:String(err).slice(0,60)});
      return new Response('', {status:599});
    }
  }
  e.respondWith(go());
});
