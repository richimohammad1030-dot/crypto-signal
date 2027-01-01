// Service worker aplikasi MyTradePro: menerima notifikasi dan menyimpan tampilan. VERSI diisi sidik isi oleh alat/bangun_web.js saat situs dibangun.
const SIMPAN = "mtp-app-VERSI", ISI = ["./", "gaya.css", "aplikasi.js", "saham.js", "kalender.js", "ekonomi.js", "ekonomi.css", "insight.js", "/font/onest.woff2", "manifest.webmanifest", "ikon-192.png", "lambang.png"];

self.addEventListener("install", (e) => { self.skipWaiting(); e.waitUntil(caches.open(SIMPAN).then((c) => c.addAll(ISI.map((x) => new Request(x, { cache: "reload" }))))); });
self.addEventListener("activate", (e) => e.waitUntil(caches.keys().then((k) => Promise.all(k.filter((x) => x.startsWith("mtp-app-") && x !== SIMPAN).map((x) => caches.delete(x)))).then(() => self.clients.claim())));

// Tampilan: dibuka dari simpanan supaya langsung muncul; versi baru dipasang utuh oleh pemasangan service worker (nama SIMPAN berganti tiap isi aplikasi berubah).
// Data saham: jaringan dulu, simpanan bila tidak tersambung. Data sinyal tidak pernah diambil dari simpanan.
self.addEventListener("fetch", (e) => {
  const u = new URL(e.request.url);
  if (e.request.method !== "GET" || u.origin !== location.origin) return;
  if (/^\/data\/(hp-|saham)/.test(u.pathname)) {
    e.respondWith(fetch(e.request).then((r) => { if (r.ok) { const s = r.clone(); e.waitUntil(caches.open("mtp-data").then((c) => c.put(e.request, s))); } return r; }).catch(() => caches.match(e.request).then((r) => r || Response.error()))); return;
  }
  if (!u.pathname.startsWith("/app/") && u.pathname !== "/font/onest.woff2") return;
  const kunci = e.request.mode === "navigate" ? "./" : e.request;
  e.respondWith(caches.open(SIMPAN).then((c) => c.match(kunci)).then((r) => r || fetch(e.request)));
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
