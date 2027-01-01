/* Hasil rilis ekonomi yang baru keluar (Cloudflare Pages Function, GET /api/rilis), dipakai kalender di situs dan aplikasi.
   Hanya angka untuk kemarin sampai besok, dengan kode jadwal yang sama seperti web/data/hp-ekonomi.json. Disimpan 60 detik di Cloudflare supaya sumbernya tidak dibebani.
   Sumber: biquote.io. Gagal = 502, dan halaman tetap memakai angka dari berkasnya. */
export const kode = (cc, n) => { let h = 2166136261; for (const b of new TextEncoder().encode(cc + n)) h = Math.imul(h ^ b, 16777619) >>> 0; return h.toString(16); };   // sama dengan kode() di alat/kalender_ekonomi.py

export async function onRequestGet({ request, waitUntil }) {
  const simpan = caches.default, kunci = new Request(new URL("/api/rilis", request.url)), ada = await simpan.match(kunci); if (ada) return ada;
  const tgl = (k) => new Date(Date.now() + k * 864e5).toISOString().slice(0, 10), H = { "content-type": "application/json; charset=utf-8", "x-robots-tag": "noindex" };
  try {
    const r = await fetch(`https://biquote.io/api/calendar?from=${tgl(-1)}&to=${tgl(2)}&countries=US,EU,DE,GB,JP,AU,CA,NZ,CH&type=indicator&limit=500`, { headers: { "user-agent": "MyTradePro-kalender/1.0" }, signal: AbortSignal.timeout(8000) });
    if (!r.ok) throw new Error(r.status);
    const L = (await r.json()).filter((x) => x.actual !== null || x.forecast !== null).map((x) => [kode(x.countryCode, x.name), Date.parse(x.time) / 1000, x.actual, x.forecast, x.revisedPrevious ?? x.previous]);
    const o = new Response(JSON.stringify({ r: L }), { headers: { ...H, "cache-control": "public, max-age=60" } }); waitUntil(simpan.put(kunci, o.clone())); return o;
  } catch (e) { return new Response('{"r":[]}', { status: 502, headers: { ...H, "cache-control": "no-store" } }); }
}
