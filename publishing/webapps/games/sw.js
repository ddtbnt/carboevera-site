// Written by tool/build_web.py. Keeps the whole app on the device so it opens without a connection.
const VERSION = 'games-2a0cb5783a11';
const FILES = ["assets/AssetManifest.bin", "assets/AssetManifest.bin.json", "assets/FontManifest.json", "assets/NOTICES", "assets/assets/fonts/NotoSans-Italic.ttf", "assets/assets/fonts/NotoSans-Regular.ttf", "assets/assets/fonts/NotoSans-SemiBold.ttf", "assets/assets/fonts/NotoSansMath-Subset.ttf", "assets/assets/games.json", "assets/assets/www/adventure/element-stories-fr.js", "assets/assets/www/adventure/element-stories-vi.js", "assets/assets/www/adventure/games-data.js", "assets/assets/www/adventure/games-engine.js", "assets/assets/www/adventure/games.css", "assets/assets/www/adventure/games/biosphere-balance.js", "assets/assets/www/adventure/games/cosmic-army-runner.js", "assets/assets/www/adventure/games/element-fusion-2048.js", "assets/assets/www/adventure/games/evera-escalation-lab.js", "assets/assets/www/adventure/games/genetic-code-breaker.js", "assets/assets/www/adventure/games/gravity-encounters/catalog.js", "assets/assets/www/adventure/games/gravity-encounters/endless.js", "assets/assets/www/adventure/games/gravity-encounters/engine.js", "assets/assets/www/adventure/games/gravity-encounters/gravity-slingshot.js", "assets/assets/www/adventure/games/gravity-encounters/moon-model.js", "assets/assets/www/adventure/games/orbital-saucer-breaker.js", "assets/assets/www/adventure/games/primeval-descent/catalog.js", "assets/assets/www/adventure/games/primeval-descent/orbits.js", "assets/assets/www/adventure/games/primeval-descent/primeval-drop.js", "assets/assets/www/adventure/games/primeval-descent/rules.js", "assets/assets/www/adventure/games/solar-flare-dash.js", "assets/assets/www/adventure/games/solar-system-voyage.css", "assets/assets/www/adventure/games/solar-system-voyage.js", "assets/assets/www/adventure/games/stardust-defender.js", "assets/assets/www/adventure/games/stardust-flap.js", "assets/assets/www/adventure/stardust-observatory.v1.css", "assets/assets/www/adventure/stardust-observatory.v1.js", "assets/assets/www/app.css", "assets/assets/www/biosphere-balance.en.html", "assets/assets/www/biosphere-balance.fr.html", "assets/assets/www/biosphere-balance.vi.html", "assets/assets/www/cosmic-army-runner.en.html", "assets/assets/www/cosmic-army-runner.fr.html", "assets/assets/www/cosmic-army-runner.vi.html", "assets/assets/www/element-fusion-2048.en.html", "assets/assets/www/element-fusion-2048.fr.html", "assets/assets/www/element-fusion-2048.vi.html", "assets/assets/www/evera-escalation-lab.en.html", "assets/assets/www/evera-escalation-lab.fr.html", "assets/assets/www/evera-escalation-lab.vi.html", "assets/assets/www/genetic-code-breaker.en.html", "assets/assets/www/genetic-code-breaker.fr.html", "assets/assets/www/genetic-code-breaker.vi.html", "assets/assets/www/gravity-slingshot.en.html", "assets/assets/www/gravity-slingshot.fr.html", "assets/assets/www/gravity-slingshot.vi.html", "assets/assets/www/orbital-saucer-breaker.en.html", "assets/assets/www/orbital-saucer-breaker.fr.html", "assets/assets/www/orbital-saucer-breaker.vi.html", "assets/assets/www/primeval-drop.en.html", "assets/assets/www/primeval-drop.fr.html", "assets/assets/www/primeval-drop.vi.html", "assets/assets/www/reader.css", "assets/assets/www/solar-flare-dash.en.html", "assets/assets/www/solar-flare-dash.fr.html", "assets/assets/www/solar-flare-dash.vi.html", "assets/assets/www/solar-system-voyage.en.html", "assets/assets/www/solar-system-voyage.fr.html", "assets/assets/www/solar-system-voyage.vi.html", "assets/assets/www/stardust-defender.en.html", "assets/assets/www/stardust-defender.fr.html", "assets/assets/www/stardust-defender.vi.html", "assets/assets/www/stardust-flap.en.html", "assets/assets/www/stardust-flap.fr.html", "assets/assets/www/stardust-flap.vi.html", "assets/fonts/MaterialIcons-Regular.otf", "assets/fonts/fallback/Roboto-Regular.ttf", "assets/packages/material_ui/shaders/ink_sparkle.frag", "assets/shaders/ink_sparkle.frag", "assets/shaders/stretch_effect.frag", "canvaskit/canvaskit.js", "canvaskit/canvaskit.wasm", "flutter.js", "flutter_bootstrap.js", "icons/apple-touch-icon.png", "icons/icon-192.png", "icons/icon-512.png", "icons/maskable-512.png", "./", "main.dart.js", "manifest.json", "version.json"];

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
      if (name.startsWith('games-') && name !== VERSION) await caches.delete(name);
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
