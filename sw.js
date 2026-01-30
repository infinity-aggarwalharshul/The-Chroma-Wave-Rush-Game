const CACHE_NAME = "chromawave-v6-cortex-v1";
const ASSETS = [
  "./",
  "./index.html",
  "./manifest.webmanifest",
  "./icon_512.png",
  "./icon_192.png",
  "https://fonts.googleapis.com/css2?family=Exo+2:ital,wght@0,100..900;1,100..900&family=Orbitron:wght@400..900&display=swap",
  "https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js",
  "https://sdk.crazygames.com/crazygames-sdk-v3.js",
];

// Installation & Caching
self.addEventListener("install", (event) => {
  event.waitUntil(
    caches.open(CACHE_NAME).then((cache) => {
      console.log("SW | Caching assets");
      return cache.addAll(ASSETS);
    }),
  );
  self.skipWaiting();
});

// Activation & Cleanup
self.addEventListener("activate", (event) => {
  event.waitUntil(
    caches.keys().then((keys) => {
      return Promise.all(
        keys.map((key) => {
          if (key !== CACHE_NAME) {
            console.log("SW | Cleaning old cache", key);
            return caches.delete(key);
          }
        }),
      );
    }),
  );
});

// Strategy: Cache First, Network Fallback
self.addEventListener("fetch", (event) => {
  event.respondWith(
    caches.match(event.request).then((cachedResponse) => {
      if (cachedResponse) return cachedResponse;
      return fetch(event.request).catch(() => {
        // Optional: Return a custom offline page if both fail
      });
    }),
  );
});
