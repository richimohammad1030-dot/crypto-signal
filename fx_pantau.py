"""PEMANTAU SINYAL FX MAJOR (pemilik, 22 Des 2026): tiap 15 menit (07:00-21:00 WIB, Selasa-Jumat) cek apakah harga sudah dekat level
(<= 0,15 ATR harian). Hanya order yang dekat dikirim ke Telegram; sekali kirim berlaku s.d. 23:00. Aturan = forex_major/fx_live.putuskan (sama dengan riset
riset/fx/eksperimen/kirim_dekat.py). Terisi/SL/TP tetap dilacak fx_bot.py dari candle H1 Dukascopy memakai catatan fx_sinyal.json.
Harga berjalan: Yahoo Finance 5 menit, dikalibrasi ke Dukascopy + selisih Exness (galat p90 <= 1,5 pip; USDCAD 2,5). Workflow: .github/workflows/fx-pantau.yml
(satu run memantau +-1 jam lalu digantikan run berikutnya). Pemakaian: python fx_pantau.py [--sekali] [--uji: tanpa kirim/simpan]"""
import json, os, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "forex_major"))
import cadangan, libur
import fx_live as F, backtest as B
import fx_templates as T
from fx_bot import CACHE_FILE, CRYPTO_STATE, _repo_rows, digits, ke_exness, jam_hilang_fx
FILE = os.path.join(HERE, "fx_sinyal.json")
UJI = "--uji" in sys.argv


def tg(text, publik=True):
    if UJI: print(text, "\n"); return
    import web
    from signal_bot import tg_send
    tujuan = json.load(open(CRYPTO_STATE)).get("gold_channel_id") if publik and os.environ.get("FX_TUJUAN") == "kanal" else None
    tg_send(text, chat=tujuan, markup=web.markup("fx") if publik else None)


def baca():
    return json.load(open(FILE)) if os.path.exists(FILE) else {"sinyal": {}, "cek": {}}


def git(*a):
    return subprocess.run(["git", "-C", HERE, *a], capture_output=True, text=True)


def simpan(S, pesan):
    for k in ("sinyal", "cek"): S[k] = {d: v for d, v in S[k].items() if int(d) >= time.time() // 86400 - 400}
    json.dump(S, open(FILE, "w"), indent=1)
    if UJI or not os.environ.get("GITHUB_ACTIONS"): return
    git("add", "fx_sinyal.json")
    if git("diff", "--cached", "--quiet").returncode == 0: return
    git("commit", "-m", pesan)
    for k in range(8):
        git("pull", "--rebase", "-q")
        if git("push", "-q").returncode == 0: return
        time.sleep(3 + 2 * k)
    print("GAGAL push fx_sinyal.json")


def data_h1(now, y60):
    """Candle H1 (harga Exness) tiap pair: file repo + cache bot; jam yang belum ada (mis. ujung hari kemarin saat 07:00) diisi Yahoo terkalibrasi."""
    cache = json.load(open(CACHE_FILE)) if os.path.exists(CACHE_FILE) else {}; out, off = {}, {}
    for p in F.PAIRS:
        b = {r[0]: r for r in _repo_rows(p, now - 420 * 86400)}
        for r in cache.get(p, []): b[r[0]] = r
        rows = [b[k] for k in sorted(b)]; alt = y60.get(p) or []
        off[p] = cadangan.kalibrasi(rows, alt)
        hilang = jam_hilang_fx({r[0] for r in rows}, now)
        if hilang and alt: rows = sorted(rows + cadangan.isi_jam(rows, alt, hilang, digits(p)), key=lambda r: r[0])
        rows = ke_exness(p, rows); geser = F and ke_exness(p, [[0, 0.0, 0.0, 0.0, 0.0]])[0][1]
        out[p] = B.Pair(p, rows)
        off[p] = None if off[p] is None else off[p] - geser            # Yahoo - harga Exness
    return out, off


def harga_kini(P5, off, H1, d, now):
    """{pair: (harga, high hari ini, low hari ini)}; pair tanpa harga segar (> 10 menit) dilewati. Rentang hari = Yahoo 5m DAN candle H1 Dukascopy."""
    out = {}
    for p, rows in P5.items():
        if off.get(p) is None: continue
        semua = [x for x in rows if x[0] <= now]; r = [x for x in semua if x[0] >= d * 86400]      # tepat 07:00 candle hari ini belum ada -> rentang kosong
        if not semua or now - semua[-1][0] > 660: continue
        h = H1[p]; m = h.t >= d * 86400
        hi = max([x[2] - off[p] for x in r] + (h.h[m].tolist() if m.any() else []), default=-1e9); lo = min([x[3] - off[p] for x in r] + (h.l[m].tolist() if m.any() else []), default=1e9)
        out[p] = (semua[-1][4] - off[p], hi, lo)
    return out


def cek(t, S, now=None, sumber=None):
    """Satu pengecekan pada tanda waktu t (kelipatan 15 menit). Return (sinyal baru, jumlah pair dengan harga)."""
    now = now or time.time(); d = t // 86400
    if not F.AWAL <= t - d * 86400 <= F.AKHIR or d < F.MULAI_KIRIM or (d + 3) % 7 in (0, 5, 6) or libur.nama_utc("fx", d * 86400): return [], None
    ambil = sumber or (lambda p, tf: cadangan.yahoo5(cadangan.YAHOO_FX[p]) if tf == 5 else cadangan.yahoo(cadangan.YAHOO_FX[p], 5, now))
    H1, off = data_h1(now, {p: ambil(p, 60) for p in F.PAIRS})
    lv = [z for P in H1.values() for z in F.level_hari(P, d)]
    for z in lv: z["price"] = round(z["price"], digits(z["pair"]))
    H = harga_kini({p: ambil(p, 5) for p in F.PAIRS}, off, H1, d, now)
    hari = S["sinyal"].setdefault(str(d), []); baru = F.putuskan(lv, H, t, hari)
    for x in baru:
        x["sl"], x["tp"] = round(x["sl"], digits(x["pair"])), round(x["tp"], digits(x["pair"])); x["conv"] = F.conviction(H1[x["pair"]], d, x["side"])[0]
    hari += baru
    if not hari: S["sinyal"].pop(str(d))
    print(time.strftime("%H:%M UTC", time.gmtime(t)), "harga", len(H), "level", len(lv), "| terdekat",
          ", ".join(f"{z['pair']} {'BUY' if z['side'] > 0 else 'SELL'} {(z['price'] - H[z['pair']][0]) * z['side'] / z['a']:+.2f} ATR"
                    for z in sorted((z for z in lv if z["pair"] in H), key=lambda z: abs(z["price"] - H[z["pair"]][0]) / z["a"])[:3]), "| kirim", [x["pair"] for x in baru], flush=True)
    return baru, len(H)


def main():
    mulai = time.time(); durasi = float(os.environ.get("FX_PANTAU_MENIT", "50")) * 60; akhir_t = None; gagal = 0; risk = float(os.environ.get("FX_RISK_PCT") or F.RISK_PCT)
    while True:
        now = time.time(); t = int(now // F.LANGKAH) * F.LANGKAH; jam = now % 86400
        if 86400 - jam <= 1800 and "--sekali" not in sys.argv: time.sleep(86400 - jam + 3); continue       # dinyalakan sesaat sebelum 07:00 WIB
        if (now // 86400 + 3) % 7 in (0, 5, 6) or jam > F.AKHIR + 900: print("Di luar jam pantau"); return
        if t != akhir_t and now - t <= 480:
            akhir_t = t
            if os.environ.get("GITHUB_ACTIONS"): git("pull", "--rebase", "-q")
            S = baca(); k = str(t // 86400)
            if t not in S["cek"].get(k, []):                                       # run ganda: tanda waktu yang sama tidak dicek dua kali
                try: baru, n = cek(t, S)
                except Exception as e: baru, n = [], 0; print("Pengecekan gagal:", repr(e)[:200])
                if n is not None:
                    if n >= 5: S["cek"].setdefault(k, []).append(t); gagal = 0
                    else:
                        gagal += 1
                        if gagal == 3: tg("⚠️ Pemantau FX: harga berjalan (Yahoo) tidak tersedia ±45 menit. Sinyal FX tertunda sampai harga kembali.", publik=False)
                    if baru:
                        json.dump(S, open(FILE, "w"), indent=1); tg(T.dekat(baru, now, risk, F.LEWAT))
                    simpan(S, "fx sinyal " + time.strftime("%Y-%m-%dT%H:%M", time.gmtime(t)))
        if "--sekali" in sys.argv or time.time() - mulai > durasi: return
        time.sleep(max(3, min(t + F.LANGKAH + 4 - time.time(), 300)))


def diagnosa():
    """--diagnosa: cek harga & level sekali dengan harga hidup, tanpa kirim dan tanpa simpan (uji dari server GitHub)."""
    global UJI
    UJI = True; F.MULAI_KIRIM = 0; now = time.time(); d = int(now // 86400)
    baru, n = cek(min(int(now // 900) * 900, d * 86400 + F.AKHIR), {"sinyal": {}, "cek": {}}, now=now)
    print("DIAGNOSA:", n, "dari 7 pair punya harga segar")
    if baru: print(T.dekat(baru, now, F.RISK_PCT, F.LEWAT))


if __name__ == "__main__":
    diagnosa() if "--diagnosa" in sys.argv else main()
