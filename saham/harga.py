"""HARGA SAHAM & INDEKS, tiap hari bursa. Sumber: Google Sheets "Harga Pasar MyTradePro" (fungsi GOOGLEFINANCE); emas dan Bitcoin dari Binance.

Aturan: - harga hanya diambil saat bursanya tutup, supaya yang tampil selalu harga penutupan;
        - harga yang melompat > 36% dari harga tersimpan ditahan (kemungkinan pecah saham) sampai data laporan ikut disesuaikan;
        - bila sumber gagal, berkas lama tidak disentuh, sehingga situs tetap memakai data terakhir beserta tanggalnya.
Pakai: python saham/harga.py [--uji]"""
import csv, datetime as dt, io, json, os, sys
from collections import Counter
from zoneinfo import ZoneInfo
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from umum import F_HARGA, F_LAPORAN, baca, kabari, tulis, unduh, ringkas

LEMBAR = "1cnIA-YsfQ4dHszajYow3oFtrwbTt6EOat6dSk4M7ZKE"
JKT, NYC = ZoneInfo("Asia/Jakarta"), ZoneInfo("America/New_York")
LOMPAT = 1.36
INDEKS = {"IHSG": "id", "LQ45": "id", "IDX30": "id", "S&P 500": "us", "Nasdaq": "us", "Dow Jones": "us"}


def lembar(tab):
    t = unduh(f"https://docs.google.com/spreadsheets/d/{LEMBAR}/gviz/tq?tqx=out:csv&sheet={tab}")
    if t.lstrip()[:1] == "<": raise RuntimeError(f"lembar {tab} tidak bisa dibaca")
    return list(csv.reader(io.StringIO(t)))[1:]


def angka(x):
    try: v = float(x)
    except (TypeError, ValueError): return None
    return v if v == v and abs(v) < 1e12 else None


def tanggal(x):
    try: return dt.datetime.strptime(x.split(" ")[0], "%m/%d/%Y").date().isoformat()
    except (ValueError, AttributeError): return None


def tutup(pasar, kini):
    """True bila bursa sedang tutup (harga di lembar = harga penutupan)."""
    if pasar == "id": t, a, z = kini.astimezone(JKT), (8, 45), (16, 20)
    else: t, a, z = kini.astimezone(NYC), (9, 25), (16, 20)
    return t.weekday() > 4 or not a <= (t.hour, t.minute) <= z


def susun_saham(baris, lama, acuan, pasar):
    """-> (tanggal, {kode: [harga, perubahan%]}, [kode ditahan]); acuan = harga saat laporan terakhir disusun."""
    h, tgl, tahan = {}, Counter(), []
    for b in baris:
        id_ = b[0].startswith("IDX:")
        if id_ != (pasar == "id"): continue
        k = b[0].split(":")[-1].replace(".", "-"); p, c, t = angka(b[1]), angka(b[2]), tanggal(b[3])
        if acuan and k not in acuan: continue                                                   # kode di lembar yang tidak dipantau situs
        if not p or p <= 0 or c is None or abs(c) > 100 or not t: continue
        dekat = [x for x in ((lama.get(k) or [None])[0], acuan.get(k)) if x]
        if dekat and all(max(p / x, x / p) > LOMPAT for x in dekat): tahan.append(k); continue
        hi, lo = (angka(b[5]), angka(b[6])) if len(b) > 6 else (None, None)                      # tertinggi dan terendah 52 minggu; saham AS yang kisarannya 15 kali lebih dikosongkan, karena Google belum menyesuaikan pecah saham (BKNG) atau mencampur kode lama (BNY)
        h[k] = [p, round(c, 2)] + ([max(hi, p), min(lo, p)] if hi and lo and 0 < lo <= hi and hi / lo < (40 if id_ else 15) else []); tgl[t] += 1
    return (tgl.most_common(1)[0][0] if tgl else None), h, tahan


def binance():
    out = []
    try:
        for nama, s in (("Emas", "PAXGUSDT"), ("Bitcoin", "BTCUSDT")):
            j = json.loads(unduh(f"https://data-api.binance.vision/api/v3/ticker/24hr?symbol={s}", detik=20))
            out.append([nama, float(j["lastPrice"]), round(float(j["priceChangePercent"]), 2)])
    except Exception as e: print("binance dilewati:", e)
    return out


def main(uji=False):
    kini = dt.datetime.now(dt.timezone.utc); lama, lap = baca(F_HARGA, "SAHAM_HARGA"), baca(F_LAPORAN, "SAHAM_LAPORAN")
    try: ix, sh = lembar("Indeks"), lembar("Saham")
    except Exception as e:
        kabari(f"Harga saham gagal diambil: {e}. Situs tetap memakai data terakhir."); return 1
    baru = {"diperbarui": kini.isoformat(timespec="seconds"), "id": lama.get("id"), "us": lama.get("us")}
    pas = {x[0]: x for x in lama.get("pasar", [])}; masalah = []
    for m in ("id", "us"):
        if not tutup(m, kini): print(m, "masih buka, harga lama dipertahankan"); continue
        acuan = {r[0]: r[4 if m == "id" else 3] for r in lap.get(m, [])}; L = (lama.get(m) or {}).get("h", {})
        tgl, h, tahan = susun_saham(sh, L, acuan, m); harap = len(acuan) or len(L) or 1
        if tgl is None or len(h) + len(tahan) < .9 * harap: masalah.append(f"{m}: hanya {len(h)} dari {harap} saham terbaca"); continue
        if (lama.get(m) or {}).get("tgl", "") > tgl: masalah.append(f"{m}: data {tgl} lebih lama dari yang tersimpan"); continue
        hilang = {k: v for k, v in L.items() if k in acuan and k not in h and k not in tahan}
        baru[m] = {"tgl": tgl, "h": {**hilang, **h}, "tahan": tahan}
        if set(tahan) - set((lama.get(m) or {}).get("tahan", [])): masalah.append(f"{m}: harga melompat, ditahan: {', '.join(tahan)}")
        for b in ix:
            if INDEKS.get(b[0]) != m: continue
            p, c, t = angka(b[2]), angka(b[3]), tanggal(b[5])
            if p and c is not None and abs(c) < 15 and t: pas[b[0]] = [b[0], p, round(c, 2), t]
            else: masalah.append(f"indeks {b[0]} kosong")
    wib = kini.astimezone(JKT).date().isoformat()
    for b in ix:
        v = angka(b[2])
        if b[0] == "USD/IDR" and v and 5000 < v < 60000:
            q = pas.get("USD/IDR"); dasar = q[4] if q and len(q) > 4 and q[3] == wib else q[1] if q else None
            pas["USD/IDR"] = ["USD/IDR", round(v, 2), round((v / dasar - 1) * 100, 2) if dasar else None, wib, dasar or v]
        if b[0].startswith("Obligasi AS") and v and 1 < v / 10 < 20: pas["Obligasi AS"] = ["Obligasi AS", round(v / 10, 2), None, wib]
    for x in binance(): pas[x[0]] = [*x, wib]
    urut = ["IHSG", "LQ45", "IDX30", "S&P 500", "Nasdaq", "Dow Jones", "USD/IDR", "Emas", "Bitcoin", "Obligasi AS"]
    baru["pasar"] = [pas[k] for k in urut if k in pas]
    for m in ("id", "us"):
        d = baru.get(m)
        print(m, d and d["tgl"], d and len(d["h"]), "saham, ditahan", d and d.get("tahan"))
        if d and (kini.date() - dt.date.fromisoformat(d["tgl"])).days > 6: masalah.append(f"{m}: harga terakhir {d['tgl']}, sudah lebih dari 6 hari")
    print("pasar:", [x[:4] for x in baru["pasar"]])
    if not uji and baru["id"] and baru["us"]: tulis(F_HARGA, "SAHAM_HARGA", baru)
    ringkas("Harga saham", "; ".join([f"{m} {baru[m]['tgl']} {len(baru[m]['h'])} saham" for m in ("id", "us") if baru.get(m)] + [f"{len(baru['pasar'])} indeks dan harga pasar"] + masalah), bool(masalah))
    if masalah: kabari("Harga saham MyTradePro: " + "; ".join(masalah))
    return 0


if __name__ == "__main__":
    sys.exit(main("--uji" in sys.argv))
