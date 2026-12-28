/* Web proyek bot trading — kode bersama semua halaman. */
var SUPA = "https://nhbyarsjourxjxtigmrb.supabase.co";
var KUNCI = "sb_publishable_aHGGKQv3cCWOJVWjdeIGMQ_NlyjAxLR";
var RAW = "https://raw.githubusercontent.com/richimohammad1030-dot/crypto-signal/main/";

var BOT = {
  xau:      {kode: "SYS-01", horizon: "Intraday · tutup harian", cakupan: "Spot Gold (XAU/USD)",
             nama: "XAU/USD", lengkap: "XAU/USD · Intraday", kanal: "Channel XAU & Forex", file: "gold_state.json", ri: 6, ti: 3, tf: "H1",
             ket: "Sinyal intraday emas yang dirilis setiap hari bursa, lengkap dengan entry, stop loss, dan target. Seluruh posisi diselesaikan di hari yang sama."},
  fx:       {kode: "SYS-02", horizon: "Intraday · eksposur dibatasi", cakupan: "7 pasangan mayor",
             nama: "Forex Major", lengkap: "Forex Major · Intraday", kanal: "Channel XAU & Forex", file: "fx_state.json", ri: 6, ti: 3, tf: "H1",
             ket: "Sinyal intraday untuk tujuh pasangan mata uang utama (EUR/USD, GBP/USD, USD/JPY, AUD/USD, USD/CAD, USD/CHF, NZD/USD). Eksposur dibatasi per hari dan seluruh posisi diselesaikan di hari yang sama."},
  swing:    {kode: "SYS-03", horizon: "Multi-hari · swing", cakupan: "Kripto berkapitalisasi besar",
             nama: "Crypto Swing", lengkap: "Crypto Futures · Swing", kanal: "Channel Crypto", file: "state.json", ri: 6, ti: 3, tf: "H1",
             ket: "Sinyal swing pada aset kripto berkapitalisasi besar. Posisi dapat bertahan beberapa hari dengan manajemen risiko yang terukur."},
  intraday: {kode: "SYS-04", horizon: "Intraday · durasi terbatas", cakupan: "Futures kripto likuid",
             nama: "Crypto Intraday", lengkap: "Crypto Futures · Intraday", kanal: "Channel Crypto", file: "intraday_state.json", ri: 7, ti: 4, tf: "M15",
             ket: "Sinyal harian pada aset kripto likuid dengan target dan stop loss yang terukur serta durasi posisi yang terbatas."}
};
var URUT = ["xau", "fx", "swing", "intraday"];
var TG = {xau: "https://t.me/callmyxau", fx: "https://t.me/callmyxau", swing: "https://t.me/callcoinbybot", intraday: "https://t.me/callcoinbybot"};
var IKON_TG = '<svg viewBox="0 0 24 24" width="18" height="18" fill="currentColor" aria-hidden="true"><path d="M21.4 3.6 2.9 10.7c-1.3.5-1.3 1.2-.2 1.5l4.7 1.5 1.8 5.6c.2.6.1.9.8.9.5 0 .7-.2 1-.5l2.3-2.2 4.7 3.5c.9.5 1.5.2 1.7-.8l3.1-14.6c.3-1.3-.5-1.9-1.4-1.5zM8.6 13.4l9.9-6.3c.5-.3.9-.1.5.2l-8.5 7.7-.3 3.6-1.6-5.2z"/></svg>';
function tombolTG(b, teks) { return '<a class="tombol tg" href="' + TG[b] + '" target="_blank" rel="noopener">' + IKON_TG + (teks || "Gabung channel") + '</a>'; }

var IKON = {
  beranda: '<path d="M3 11.5 12 4l9 7.5"/><path d="M5 10v10h14V10"/>',
  sinyal: '<path d="M3 17l5-6 4 3 6-8 3 4"/><path d="M3 21h18"/>',
  kinerja: '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
  riset: '<circle cx="11" cy="11" r="6"/><path d="m20 20-4.5-4.5"/>',
  changelog: '<path d="M12 7v5l3 2"/><circle cx="12" cy="12" r="9"/>',
  jurnal: '<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M9 8h6M9 12h6M9 16h3"/>'
};
var HAL = [["index.html", "beranda", "Beranda"], ["sinyal.html", "sinyal", "Sinyal"], ["kinerja.html", "kinerja", "Kinerja"],
           ["riset.html", "riset", "Riset"], ["changelog.html", "changelog", "Changelog"], ["jurnal.html", "jurnal", "Jurnal"]];

function $(id) { return document.getElementById(id); }
function esc(s) { return String(s == null ? "" : s).replace(/[&<>"]/g, function (c) { return {"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;"}[c]; }); }
function svg(p, k) { return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"' + (k ? ' class="' + k + '"' : "") + '>' + p + '</svg>'; }

// Publik tidak melihat nama indikator (Pemilik, 26 Des 2026). Sudah disaring di database (analisa_publik); ini lapis kedua. Catatan lengkap: Ruang Owner, tab Sinyal (tabel owner_analisa).
function analisaPublik(t) { return String(t || "").replace(/ \([^()]*(?:EMA|ATR)\d*[^()]*\)/g, ""); }

function tema() {
  var t = document.documentElement.dataset.theme === "gelap" ? "terang" : "gelap";
  document.documentElement.dataset.theme = t;
  try { localStorage.setItem("tema", t); } catch (e) {}
  document.dispatchEvent(new Event("tema"));
}

function kerangka() {
  var aktif = document.body.dataset.hal;
  var logo = '<span class="logo">' + URUT.map(function (b) { return '<i class="bot-' + b + '" style="background:var(--w)"></i>'; }).join("") + '</span>';
  var nav = HAL.map(function (h) { return '<a href="' + h[0] + '"' + (h[1] === aktif ? ' aria-current="page"' : "") + '>' + h[2] + '</a>'; }).join("");
  var bulan = '<path d="M20 14.5A8 8 0 0 1 9.5 4 8 8 0 1 0 20 14.5z"/>';
  var matahari = '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>';
  var h = document.createElement("header"); h.className = "atas";
  h.innerHTML = '<div class="isi"><a class="merek" href="index.html">' + logo + '<span>MyTradePro</span></a><nav class="nav">' + nav +
    '</nav><span class="status-live" id="status-live"><i></i><span>Sistem aktif</span></span><button class="tema" aria-label="Ganti tema terang/gelap" onclick="tema()">' + svg(bulan) + '</button></div>';
  document.body.prepend(h);
  var b = document.createElement("nav"); b.className = "bawah"; b.setAttribute("aria-label", "Navigasi");
  b.innerHTML = HAL.map(function (x) { return '<a href="' + x[0] + '"' + (x[1] === aktif ? ' aria-current="page"' : "") + '>' + svg(IKON[x[1]]) + x[2] + '</a>'; }).join("");
  document.body.append(b);
  var k = document.createElement("footer"); k.className = "kaki";
  k.innerHTML = '<div class="teks"><b>MyTradePro · Sinyal Trading Sistematis</b>' +
    '<div>Konten di situs ini bersifat informasi dan edukasi, bukan ajakan untuk membeli atau menjual. Trading mengandung risiko tinggi; kinerja masa lalu tidak menjamin hasil di masa depan. Gunakan manajemen risiko dan keputusan Anda sendiri.</div></div>' +
    '<div class="tg"><a href="' + TG.xau + '" target="_blank" rel="noopener">@callmyxau</a> · <a href="' + TG.swing + '" target="_blank" rel="noopener">@callcoinbybot</a></div>';
  var m = document.querySelector("main"); if (m) m.append(k);
  var ganti = function () { h.querySelector(".tema").innerHTML = svg(document.documentElement.dataset.theme === "gelap" ? matahari : bulan); };
  ganti(); document.addEventListener("tema", ganti);
  supa("bot_signals?select=updated_at&order=updated_at.desc&limit=1").then(function (r) {
    if (r[0]) $("status-live").lastChild.textContent = "Data " + waktu(r[0].updated_at);
  }).catch(function () {});
}

function supa(path) {
  return fetch(SUPA + "/rest/v1/" + path, {headers: {apikey: KUNCI, Authorization: "Bearer " + KUNCI}, cache: "no-store"})
    .then(function (r) { if (!r.ok) throw new Error("db " + r.status); return r.json(); });
}
/* catatan changelog bertanggal depan baru tampil pada harinya (WIB) */
function sampaiHariIni() { return "&tanggal=lte." + new Date(Date.now() + 7 * 3600e3).toISOString().slice(0, 10); }
function mentah(file) {
  return fetch(RAW + file + "?t=" + Math.floor(Date.now() / 60000), {cache: "no-store"})
    .then(function (r) { if (!r.ok) throw new Error(file); return r.json(); });
}

/* riwayat trade -> [{t0,t1,R,sym}] */
function riwayat(bot) {
  var b = BOT[bot];
  return mentah(b.file).then(function (s) {
    return (s.hist || []).map(function (h) { return {sym: h[0], t0: h[b.ti - 1], t1: h[b.ti], R: +h[b.ri]}; })
      .filter(function (x) { return isFinite(x.R) && x.t1; }).sort(function (a, c) { return a.t1 - c.t1; });
  });
}
function statistik(tr) {
  var n = tr.length, menang = 0, gp = 0, gl = 0, tot = 0, puncak = 0, dd = 0, run = 0, runMax = 0;
  tr.forEach(function (x) {
    tot += x.R; if (x.R > 0) { menang++; gp += x.R; run = 0; } else { gl -= x.R; if (x.R < 0) { run++; runMax = Math.max(runMax, run); } }
    puncak = Math.max(puncak, tot); dd = Math.max(dd, puncak - tot);
  });
  return {n: n, wr: n ? menang / n : null, pf: gl > 0 ? gp / gl : (gp > 0 ? Infinity : null), tot: tot, dd: dd, runtun: runMax, rata: n ? tot / n : null};
}

function f(v) {
  if (v == null || !isFinite(v)) return "–";
  var a = Math.abs(v);
  return a >= 100 ? v.toFixed(2) : a >= 1 ? v.toFixed(4) : a >= 0.01 ? v.toFixed(5) : v.toPrecision(4);
}
function fR(v, d) { return v == null || !isFinite(v) ? "–" : (v > 0 ? "+" : "") + v.toFixed(d == null ? 2 : d) + "R"; }
function fPF(v) { return v == null ? "–" : v === Infinity ? "∞" : v.toFixed(2); }
function fPct(v) { return v == null ? "–" : Math.round(v * 100) + "%"; }
function waktu(t) {
  var d = new Date(typeof t === "number" ? (t > 1e12 ? t : t * 1000) : t);
  return d.toLocaleString("id-ID", {timeZone: "Asia/Jakarta", day: "numeric", month: "short", hour: "2-digit", minute: "2-digit"}) + " WIB";
}
function tanggal(t) {
  var d = new Date(typeof t === "number" ? t * 1000 : t);
  return d.toLocaleDateString("id-ID", {timeZone: "Asia/Jakarta", day: "numeric", month: "short", year: "numeric"});
}
var KUALITAS = {HIGH: "Tinggi", MEDIUM: "Sedang", LOW: "Rendah"};
var STATUS = {pending: "Menunggu", aktif: "Berjalan", tp: "Profit", sl: "Loss", be: "Impas", terisi: "Terisi", kadaluarsa: "Kadaluarsa", batal: "Batal", selesai: "Selesai"};
function tabBot(daftar, aktif, fn, semua) {
  return daftar.map(function (b) {
    return '<button role="tab" class="bot-' + b + '" aria-selected="' + (b === aktif) + '" onclick="' + fn + '(\'' + b + '\')">' +
      (b === "semua" ? (semua || "Semua sistem") : '<span class="tanda"></span>' + BOT[b].nama) + '</button>';
  }).join("");
}
function chipStatus(s) { return '<span class="chip st-' + esc(s) + '"><span class="t"></span>' + (STATUS[s] || esc(s)) + '</span>'; }

function warna(n) { return getComputedStyle(document.documentElement).getPropertyValue(n).trim(); }

document.addEventListener("DOMContentLoaded", kerangka);
