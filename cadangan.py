"""Sumber data CADANGAN (redundan) untuk bot XAU & FX (pemilik 18 Des 2026: "data bolong masih sering ditemukan,
tambahkan sumber lain sebagai redundan selain Setra & Dukascopy").

Urutan sumber:
  XAU : Setra (utama) -> Dukascopy BID -> Hyperliquid xyz:GOLD -> Yahoo GC=F
  FX  : Dukascopy BID (utama) -> Yahoo Finance (EURUSD=X, JPY=X, ...)
Hyperliquid xyz:GOLD (perp emas, oracle spot) dan Yahoo GC=F (futures COMEX) tidak sama persis dengan harga spot broker,
jadi harganya DIKALIBRASI: dikurangi median selisih close terhadap data utama pada candle yang tumpang tindih (72 jam
terakhir). Uji 17 Des 2026 (40 hari, vs Setra): Hyperliquid sisa selisih median $0,72 (p90 $1,8); PAXG Binance $2,35
(tidak dipakai). Vela by LuxAlgo diperiksa: itu pustaka grafik (data "bring your own feed"; data CME hanya di paket
berbayar aplikasinya) -> tidak ada API data publik yang bisa diambil bot.

Candle cadangan TIDAK disimpan ke cache permanen: run berikutnya selalu mencoba sumber utama lagi.
Semua fungsi tidak pernah melempar galat: gagal -> []."""
import json, statistics, time, urllib.request

UA = {"User-Agent": "Mozilla/5.0"}
YAHOO_FX = {"EURUSD": "EURUSD=X", "GBPUSD": "GBPUSD=X", "USDJPY": "JPY=X", "AUDUSD": "AUDUSD=X",
            "USDCAD": "CAD=X", "USDCHF": "CHF=X", "NZDUSD": "NZDUSD=X"}


def _get(url, data=None, headers=None, timeout=20, coba=2):
    for k in range(coba):
        try:
            req = urllib.request.Request(url, data=data, headers=headers or UA)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return json.load(r)
        except Exception as e:
            print("cadangan gagal:", url[:70], e)
            time.sleep(2 * (k + 1))
    return None


def _closed(rows, now=None):
    now = now or time.time()
    d = {}
    for r in rows:
        if r[0] + 3600 <= now and not (r[1] == r[2] == r[3] == r[4]):
            d[r[0]] = r
    return [d[k] for k in sorted(d)]


def hyperliquid(coin="xyz:GOLD", start_s=None, now=None):
    """Candle H1 Hyperliquid (HIP-3) yang sudah close: [open_s, o, h, l, c]. Riwayat ±5000 candle."""
    now = now or time.time()
    start_s = start_s or now - 40 * 86400
    body = json.dumps({"type": "candleSnapshot", "req": {"coin": coin, "interval": "1h",
                       "startTime": int(start_s * 1000), "endTime": int(now * 1000)}}).encode()
    d = _get("https://api.hyperliquid.xyz/info", body, {"Content-Type": "application/json", **UA})
    if not isinstance(d, list):
        return []
    return _closed([[int(c["t"]) // 1000, float(c["o"]), float(c["h"]), float(c["l"]), float(c["c"])] for c in d], now)


def yahoo(sym, hari=30, now=None):
    """Candle H1 Yahoo Finance yang sudah close: [open_s, o, h, l, c] (FX = harga tengah, GC=F = futures)."""
    now = now or time.time()
    rng = "60d" if hari > 30 else ("30d" if hari > 5 else "5d")
    d = None
    for host in ("query1", "query2"):
        d = _get(f"https://{host}.finance.yahoo.com/v8/finance/chart/{sym}?interval=60m&range={rng}", coba=1)
        if d: break
    try:
        res = d["chart"]["result"][0]; q = res["indicators"]["quote"][0]
        rows = []
        for i, t in enumerate(res["timestamp"]):
            o, h, l, c = q["open"][i], q["high"][i], q["low"][i], q["close"][i]
            if None in (o, h, l, c): continue
            k = int(t) // 3600 * 3600
            rows.append([k, float(o), float(h), float(l), float(c)])
        return _closed(rows, now)
    except Exception:
        return []


def yahoo5(sym):
    """Candle 5 menit Yahoo hari ini & kemarin TERMASUK yang sedang berjalan: [open_s, o, h, l, c]. [] bila gagal."""
    for host in ("query1", "query2"):
        d = _get(f"https://{host}.finance.yahoo.com/v8/finance/chart/{sym}?interval=5m&range=2d", coba=2)
        try:
            res = d["chart"]["result"][0]; q = res["indicators"]["quote"][0]
            return [[int(t), *map(float, v)] for t, *v in zip(res["timestamp"], q["open"], q["high"], q["low"], q["close"]) if None not in v]
        except Exception:
            continue
    return []


def kalibrasi(ref, alt, n=72, minimal=10):
    """Selisih median close (alt - ref) pada candle tumpang tindih terakhir. None bila tumpang tindih < minimal."""
    R = {r[0]: r[4] for r in ref}
    beda = [a[4] - R[a[0]] for a in alt if a[0] in R][-n:]
    return statistics.median(beda) if len(beda) >= minimal else None


def geser(rows, off, nd=None):
    f = (lambda v: round(v - off, nd)) if nd is not None else (lambda v: v - off)
    return [[r[0], f(r[1]), f(r[2]), f(r[3]), f(r[4])] for r in rows]


def isi_jam(ref, alt, jam, nd=None):
    """Ambil candle alt (terkalibrasi ke ref) untuk daftar jam (open_s) yang hilang. Return list candle."""
    if not alt or not jam:
        return []
    off = kalibrasi(ref, alt)
    if off is None:
        return []
    A = {a[0]: a for a in geser(alt, off, nd)}
    return [A[k] for k in sorted(set(jam)) if k in A]
