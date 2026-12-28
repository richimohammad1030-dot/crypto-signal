// Service worker aplikasi MyTradePro: menerima notifikasi dan menyimpan tampilan supaya tetap terbuka saat sinyal internet hilang.
const SIMPAN = "mtp-app-3", ISI = ["./", "gaya.css", "aplikasi.js", "insight.js", "manifest.webmanifest", "ikon-192.png", "lambang.png"];

self.addEventListener("install", (e) => { self.skipWaiting(); e.waitUntil(caches.open(SIMPAN).then((c) => c.addAll(ISI))); });
self.addEventListener("activate", (e) => e.waitUntil(caches.keys().then((k) => Promise.all(k.filter((x) => x.startsWith("mtp-app-") && x !== SIMPAN).map((x) => caches.delete(x)))).then(() => self.clients.claim())));

// Selalu ambil versi terbaru dulu; simpanan hanya dipakai saat jaringan gagal. Data sinyal tidak pernah diambil dari simpanan.
self.addEventListener("fetch", (e) => {
  const u = new URL(e.request.url);
  if (e.request.method !== "GET" || u.origin !== location.origin || !u.pathname.startsWith("/app/")) return;
  const kunci = e.request.mode === "navigate" ? "./" : e.request;
  e.respondWith(fetch(e.request).then((r) => { if (r.ok) { const s = r.clone(); e.waitUntil(caches.open(SIMPAN).then((c) => c.put(kunci, s))); } return r; })
    .catch(() => caches.match(kunci).then((r) => r || Response.error())));
});

self.addEventListener("push", (e) => {
  let m = {}; try { m = e.data.json(); } catch (x) { /* pesan kosong */ }
  e.waitUntil(Promise.all([
    self.registration.showNotification(m.j || "MyTradePro", { body: m.i || "Ada kabar baru. Buka aplikasi.", tag: m.t, renotify: !!m.t, icon: "ikon-192.png", badge: "lambang.png", lang: "id", data: { id: m.id }, vibrate: [90, 50, 90] }),
    self.navigator.setAppBadge ? self.navigator.setAppBadge().catch(() => {}) : null,
    self.clients.matchAll({ type: "window" }).then((L) => L.forEach((c) => c.postMessage({ kabar: m }))),
  ]));
});

self.addEventListener("notificationclick", (e) => {
  e.notification.close(); const id = e.notification.data && e.notification.data.id;
  e.waitUntil(self.clients.matchAll({ type: "window", includeUncontrolled: true }).then((L) => {
    const c = L.find((x) => new URL(x.url).pathname.startsWith("/app/"));
    if (c) { c.postMessage({ buka: id || "" }); return c.focus(); }
    return self.clients.openWindow("/app/" + (id ? "?s=" + encodeURIComponent(id) : ""));
  }));
});
