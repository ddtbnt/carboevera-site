// Written by tool/build_web.py. Keeps the whole app on the device so it opens without a connection.
const VERSION = 'everaoffice-a407fa867bd5';
const FILES = ["assets/index-Bj2youGC.css","assets/index-Dl2X5OSM.js","icons/apple-touch-icon.png","icons/icon-192.png","icons/icon-512.png","icons/maskable-512.png","./","manifest.json"];

self.addEventListener('install', (event) => {
  event.waitUntil((async () => {
    const cache = await caches.open(VERSION);
    // A few requests at a time: phones drop connections when hundreds start together.
    const queue = [...FILES];
    await Promise.all(Array.from({ length: 6 }, async () => {
      while (queue.length) {
        const file = queue.shift();
        const response = await fetch(file, { cache: 'no-cache' });
        if (!response.ok) throw new Error(`${file}: ${response.status}`);
        await cache.put(file, response);
      }
    }));
  })());
});

// A new version takes over once every window of the old one is closed.
self.addEventListener('activate', (event) => {
  event.waitUntil((async () => {
    for (const name of await caches.keys()) {
      if (name.startsWith('everaoffice-') && name !== VERSION) await caches.delete(name);
    }
    await self.clients.claim();
  })());
});

self.addEventListener('fetch', (event) => {
  const url = new URL(event.request.url);
  if (event.request.method !== 'GET' || !url.href.startsWith(self.registration.scope)) return;
  event.respondWith((async () => {
    const cache = await caches.open(VERSION);
    const isStart = url.pathname === new URL(self.registration.scope).pathname;
    const cached = await cache.match(isStart ? './' : event.request, { ignoreSearch: true });
    return cached || fetch(event.request);
  })());
});
