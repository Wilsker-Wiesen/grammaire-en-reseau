// Grammaire en réseau – Jan Wilsker-Wiesen. Garde le programme en mémoire pour travailler sans Internet.
// La version est remplacée à chaque publication (tools/build_site.py).
const VERSION = 'grammaire-__VERSION__';
const FILES = __FILES__;

self.addEventListener('install', e => {
  e.waitUntil(caches.open(VERSION).then(c => c.addAll(FILES.map(f => new Request(f, { cache: 'reload' })))).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => k !== VERSION).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  // La page elle-même : d'abord Internet (pour avoir la dernière version), sinon la copie gardée
  if (req.mode === 'navigate') {
    e.respondWith(fetch(req).then(r => {
      if (r.ok && !r.redirected) { const copy = r.clone(), url = new URL(req.url); caches.open(VERSION).then(c => c.put(url.origin + url.pathname, copy)); }
      return r;
    }).catch(() => caches.match(req, { ignoreSearch: true }).then(hit => hit || caches.match('index.html'))));
    return;
  }
  // Script d'une autre version que la copie gardée : d'abord Internet, pour ne jamais mélanger ancien et nouveau
  const v = new URL(req.url).searchParams.get('v');
  if (v && 'grammaire-' + v !== VERSION && new URL(req.url).origin === self.location.origin) {
    e.respondWith(fetch(req).catch(() => caches.match(req, { ignoreSearch: true })));
    return;
  }
  // Données, scripts, polices et images : la copie gardée d'abord
  e.respondWith(caches.match(req, { ignoreSearch: true }).then(hit => hit || fetch(req).then(r => {
    if (r.ok || r.type === 'opaque') { const copy = r.clone(); caches.open(VERSION).then(c => c.put(req, copy)); }
    return r;
  })));
});
