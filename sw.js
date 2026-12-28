/* Proiect România: installable app + offline reading.
   Pages are always taken from the network first, so published corrections show at once.
   Saved copies are used only when there is no connection. No tracking, no push. */
const VERSION = 'v1';
const CORE = `pr-core-${VERSION}`;
const PAGES = `pr-pages-${VERSION}`;
const ASSETS = `pr-assets-${VERSION}`;
const OFFLINE = '/offline.html';
const LIMITS = { [PAGES]: 40, [ASSETS]: 80 };

self.addEventListener('install', event => {
  event.waitUntil(caches.open(CORE)
    .then(cache => cache.addAll([OFFLINE, '/assets/img/app/icon-192.png']))
    .then(() => self.skipWaiting()));
});

self.addEventListener('activate', event => {
  event.waitUntil(caches.keys()
    .then(keys => Promise.all(keys
      .filter(key => key.startsWith('pr-') && ![CORE, PAGES, ASSETS].includes(key))
      .map(key => caches.delete(key))))
    .then(() => self.clients.claim()));
});

async function save(name, key, response) {
  try {
    const cache = await caches.open(name);
    await cache.delete(key);
    await cache.put(key, response);
    const keys = await cache.keys();
    await Promise.all(keys.slice(0, Math.max(0, keys.length - LIMITS[name])).map(old => cache.delete(old)));
  } catch { /* storage full or unavailable: the site still works online */ }
}

async function networkFirst(event, name, key, fallback) {
  try {
    const response = await fetch(event.request);
    if (response.ok && response.type === 'basic' && !response.redirected) {
      event.waitUntil(save(name, key, response.clone()));
    }
    return response;
  } catch {
    return (await caches.match(key)) || (fallback && await caches.match(fallback)) || Response.error();
  }
}

self.addEventListener('fetch', event => {
  const { request } = event;
  const url = new URL(request.url);
  if (request.method !== 'GET' || url.origin !== location.origin) return;
  if (url.pathname.startsWith('/api/') || url.pathname.endsWith('.pdf') || request.headers.has('range')) return;
  if (request.mode === 'navigate') {
    event.respondWith(networkFirst(event, PAGES, url.origin + url.pathname, OFFLINE));
  } else if (url.pathname.startsWith('/assets/')) {
    event.respondWith(networkFirst(event, ASSETS, url.href));
  }
});
