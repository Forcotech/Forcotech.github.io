// Offline-Cache der Schallschutz-App (FR). Bei jeder inhaltlichen Änderung VERSION erhöhen.
const VERSION = 'schallschutz-fr-v14';
const FILES = ['./', 'index.html', 'manifest.webmanifest', '/schallschutz/three.min.js',
  '/schallschutz/fonts/inter-latin-400-normal.woff2', '/schallschutz/fonts/inter-latin-600-normal.woff2',
  '/schallschutz/fonts/inter-tight-latin-600-normal.woff2', '/schallschutz/fonts/inter-tight-latin-700-normal.woff2',
  '/schallschutz/icons/icon-192.png', '/schallschutz/icons/icon-512.png', '/schallschutz/icons/icon-maskable-512.png', '/schallschutz/icons/apple-touch-icon.png', '/img/forcotech-logo.png', '/toolleiste.css'];
self.addEventListener('install', e => {
  e.waitUntil(caches.open(VERSION).then(c => c.addAll(FILES)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => k.startsWith('schallschutz-fr-v') && k !== VERSION).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
// Nur eigene Caches löschen – die Sprachfassungen teilen sich den Ursprung.
// Netz zuerst (immer aktuell), offline aus dem Cache
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET' || new URL(e.request.url).origin !== location.origin) return;
  e.respondWith(fetch(e.request).then(r => {
    if (r.status === 200 && !/\.mp4$/.test(new URL(e.request.url).pathname)) { const copy = r.clone(); caches.open(VERSION).then(c => c.put(e.request, copy)); } return r;
  }).catch(() => caches.match(e.request, {ignoreSearch: true}).then(m => m || caches.match('index.html'))));
});
