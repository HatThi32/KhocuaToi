/* Service worker: mở ngay từ bộ nhớ đệm (nhanh, kể cả mạng yếu), cập nhật bản mới ở nền cho lần mở sau */
const V='hsg-v3';
self.addEventListener('install',e=>{self.skipWaiting();e.waitUntil(caches.open(V).then(c=>c.addAll(['./','./index.html','./icons/icon-192.png','./icons/icon-512.png'])).catch(()=>{}))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==V).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{
  const r=e.request;if(r.method!=='GET')return;
  const u=new URL(r.url);if(u.origin!==location.origin)return;
  e.respondWith(caches.open(V).then(c=>c.match(r,{ignoreSearch:false}).then(m=>{
    const net=fetch(r).then(res=>{if(res&&res.ok){const isDoc=r.mode==='navigate'||/index\.html$/.test(u.pathname);const cp=res.clone();
      if(m&&isDoc)Promise.all([m.clone().text(),res.clone().text()]).then(t=>{if(t[0]!==t[1])self.clients.matchAll().then(cs=>cs.forEach(x=>x.postMessage('hsg-update')))}).catch(()=>{});
      c.put(r,cp).catch(()=>{})}return res}).catch(()=>m||c.match('./index.html'));
    return m||net;
  })));
});
