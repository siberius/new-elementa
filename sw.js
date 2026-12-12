/* New Elementa: service worker pro offline běh. Verzi cache zvyšuj při vydání. */
const CACHE = 'new-elementa-v74';
const START_URL = self.registration.scope;
const ASSETS = [
  './',
  './index.html',
  './privacy.html',
  './manifest.webmanifest',
  './icons/icon-192.png',
  './icons/icon-512.png',
  './icons/icon-maskable-512.png',
  './icons/apple-touch-icon.png',
  './icons/favicon.ico',
  './icons/favicon.svg',
  './icons/icon.svg',
];

self.addEventListener('install', (event) => {
  event.waitUntil(caches.open(CACHE)
    .then(cache => cache.addAll(ASSETS.map(path => new Request(path, {cache:'reload'}))))
    .then(() => self.skipWaiting()));
});

self.addEventListener('activate', (event) => {
  event.waitUntil(caches.keys()
    .then(keys => Promise.all(keys
      .filter(key => key !== CACHE && /^new-elementa-v\d+$/.test(key))
      .map(key => caches.delete(key))))
    .then(() => self.clients.claim()));
});

self.addEventListener('fetch', (event) => {
  const request = event.request;
  if (request.method !== 'GET' || !request.url.startsWith(START_URL)) return;

  event.respondWith((async () => {
    const cache = await caches.open(CACHE);
    const cached = await cache.match(request);
    if (cached) return cached;
    try {
      const response = await fetch(request);
      if (response.ok && response.type === 'basic') {
        await cache.put(request, response.clone()).catch(() => {});
      }
      return response;
    } catch (error) {
      // Instalovaná aplikace se může otevírat i s parametry v adrese.
      const url = new URL(request.url);
      url.search = '';
      if (request.mode === 'navigate' &&
          (url.href === START_URL || url.href === new URL('./index.html', START_URL).href)) {
        const start = await cache.match(START_URL);
        if (start) return start;
      }
      throw error;
    }
  })());
});

self.addEventListener('notificationclick', (event) => {
  event.notification.close();
  event.waitUntil((async () => {
    const windows = await self.clients.matchAll({ type: 'window', includeUncontrolled: true });
    const index = new URL('./index.html', START_URL).href;
    for (const window of windows) {
      const url = new URL(window.url);
      url.search = '';
      url.hash = '';
      if (url.href === START_URL || url.href === index) return window.focus();
    }
    return self.clients.openWindow(START_URL);
  })());
});
