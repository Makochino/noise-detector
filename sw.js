// Кэшируется только оболочка приложения и её ресурсы. Записи микрофона не передаются.
const base = self.registration.scope;
const prefix = "nd22-" + base + "-";
const version = prefix + "11";
const url = file => new URL(file,base).href;
const shell = ["index.html","manifest.webmanifest","icons/nd-192.png","icons/nd-512.png","icons/nd-mask.png"];
const audio = ["limit.mp3","wheel.mp3","press.wav","release.wav","open.wav","close.wav"].map(n=>"assets/"+n);
const known = new Set([...shell,...audio].map(url));

self.addEventListener("install",event=>event.waitUntil((async()=>{
  const cache=await caches.open(version);
  await cache.addAll(shell.map(file=>new Request(url(file),{cache:"reload"})));
  await Promise.allSettled(audio.map(file=>cache.add(new Request(url(file),{cache:"reload"}))));
})()));
self.addEventListener("activate",event=>event.waitUntil((async()=>{
  const names=await caches.keys();
  await Promise.all(names.filter(k=>k.startsWith(prefix)&&k!==version).map(k=>caches.delete(k)));
  await self.clients.claim();
})()));
self.addEventListener("fetch",event=>{
  const req=event.request;
  if(req.method!=="GET" || req.headers.has("range")) return;
  const u=new URL(req.url);
  const page=req.mode==="navigate" && [base,url("index.html")].includes(u.origin+u.pathname);
  const font=["fonts.gstatic.com","fonts.googleapis.com"].includes(u.hostname);
  if(!page && !font && !known.has(u.href)) return;
  event.respondWith((async()=>{
    const cache=await caches.open(version);
    const key=page?url("index.html"):req;
    try{
      const response=await fetch(req);
      if(response.ok){
        try{await cache.put(key,response.clone());}catch{}
        return response;
      }
      return (await cache.match(key)) || response;
    }catch{
      return (await cache.match(key)) || Response.error();
    }
  })());
});
