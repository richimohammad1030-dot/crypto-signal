"""MESIN HARIAN BOT FX MAJOR — dipakai bersama oleh bot live (fx_bot.py), replay kesetaraan, dan riset.
Memakai fungsi backtest yang sama persis (riset_putaran6/7), jadi sinyal live = backtest.

Strategi live (disetujui pemilik 20 Nov 2026, riset putaran 7; rincian riset/fx/STRATEGI.md), 7 pair, risiko 0,75%/posisi:
  UTAMA   07:00 WIB Selasa-Jumat: buy stop di high minggu lalu & sell stop di low minggu lalu (OCO per pair), SL 0,3 ATR(14) D1,
          TP 0,6 ATR, SL ke entry di +0,5R. Berlaku s/d 14:00 WIB. Maks 2 posisi/hari, 1/pair, maks 2 searah USD.
  SUSULAN pair yang UTAMA-nya tidak terisi: candle close 15:00 WIB -> pasang ulang level yang belum tertembus hari itu (OCO),
          SL 0,3 ATR, TP 0,8 ATR, berlaku s/d 23:00 WIB.
  LANJUT  setelah UTAMA/SUSULAN kena TP (sebelum 20:00 WIB): market searah di candle berikutnya, SL 0,4 ATR, TP 0,3 ATR.
  Semua ditutup 23:00 WIB."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.append(os.path.dirname(HERE))
import libur
import backtest as B
import riset_putaran4 as R4
import riset_putaran6 as P6          # memasang spread asli Exness Standard Cent
import riset_putaran7 as P7

PAIRS = ["EURUSD", "GBPUSD", "USDJPY", "AUDUSD", "USDCAD", "USDCHF", "NZDUSD"]
UK = dict(dist=9.0, vol="none", dow="mon", slm=0.3, tpm=0.6, be=0.5, exp=7)
SK = dict(sl=0.3, tp=0.8, senin=False, at=0, um="mon")
B3K = dict(on="tp", dir="searah", entry="market", sl=0.4, tp=0.3)
RISK_PCT = 0.75
NAMA = {"N3": "UTAMA", "SUS": "SUSULAN", "B3": "LANJUT"}


def _sim(P, lst, d):
    return R4.simulate_be(P, lst, d) if lst and lst[0].get("be") else B.simulate_pair(P, lst, d)


def day(data, d):
    """Semua order & trade satu hari (UTC day d = 07:00 WIB s.d. 23:00 WIB) memakai data yang ada (boleh hari berjalan).
    Return dict: orders{bot: {pair: [order]}}, raw_utama (sebelum kuota), trades{bot: [trade]}."""
    out = dict(orders={"N3": {}, "SUS": {}, "B3": {}}, trades={})
    if libur.nama_utc("fx", d * 86400):                   # 25 Des & 1 Jan: pasar tutup (candle Dukascopy hari itu bukan harga broker)
        return dict(out, raw_utama=[], trades={"N3": [], "SUS": [], "B3": []})
    raw = []
    for P in data:
        lst = P6.utama_gen(UK)(P).get(d)
        if lst: out["orders"]["N3"][P.name] = lst; raw += _sim(P, lst, d)
    B.MAX_DAY = 2
    try: main = B.portfolio(raw)
    finally: B.MAX_DAY = 4
    out["raw_utama"] = raw; out["trades"]["N3"] = main
    filled = {(t["pair"], t["t"] // 86400) for t in main}; sus = []
    for P in data:
        lst = P7.sus_gen(SK, filled, UK["exp"])(P).get(d)
        if lst: out["orders"]["SUS"][P.name] = lst; sus += _sim(P, lst, d)
    out["trades"]["SUS"] = sus; b3 = []
    for P in data:
        lst = P7.bot3_gen(B3K, main + sus)(P).get(d)
        if lst: out["orders"]["B3"][P.name] = lst; b3 += _sim(P, lst, d)
    out["trades"]["B3"] = b3
    return out


# ---------------- ATURAN KIRIM (pemilik, 22 Des 2026; riset/fx/eksperimen/kirim_dekat_pradaftar.md) ----------------
# Order dikirim HANYA bila harga sudah <= X_KIRIM x ATR harian dari level (0,15 = pilihan pemilik 23 Des 01:39: hasil uji terbesar), dicek tiap 15 menit 07:00-21:00 WIB Selasa-Jumat.
# Sekali kirim berlaku s.d. 23:00, tidak dihapus/dipasang ulang 14:00-15:00. SL/TP mengikuti jam kirim: sebelum 14:00 = UTAMA, sesudahnya = SUSULAN.
# Level yang sudah tersentuh hari itu tidak dikirim. Batas: 1 per pair, 2 searah USD, 4 sinyal per hari (dihitung saat kirim -> tidak ada order yang perlu dibatalkan).
MULAI_KIRIM = 20810                     # hari UTC pertama aturan ini: 23 Des 2026
X_KIRIM, LEWAT, LANGKAH, AWAL, AKHIR = 0.15, 0.1, 900, 0, 14 * 3600


def level_hari(P, d):
    """Level minggu lalu yang masih berlaku untuk hari d: [{pair, side, price, a}]. Hanya memakai candle sebelum hari d."""
    if (d + 3) % 7 in (0, 5, 6) or libur.nama_utc("fx", d * 86400): return []
    D = P.d1; hr = D["t"] // 86400; j = int((hr < d).sum()) - 1
    if j < 110: return []
    m = (hr + 3) // 7 == (d + 3) // 7 - 1
    if not m.any(): return []
    ph, pl, a = float(D["h"][m].max()), float(D["l"][m].min()), float(B.atr(D)[j]); out = []
    if D["h"][j] < ph: out.append(dict(pair=P.name, side=1, price=ph, a=a))
    if D["l"][j] > pl: out.append(dict(pair=P.name, side=-1, price=pl, a=a))
    return out


def putuskan(lv, harga, T, sudah):
    """Sinyal yang dikirim pada waktu T. lv: hasil level_hari semua pair; harga {pair: (sekarang, high hari ini, low hari ini)};
    sudah: sinyal yang sudah dikirim hari ini."""
    d = T // 86400; jam = T - d * 86400
    if not AWAL <= jam <= AKHIR: return []
    pakai = {x["pair"] for x in sudah}; usd = {1: 0, -1: 0}
    for x in sudah: usd[B.usd_dir(x["pair"], x["side"])] += 1
    C = []
    for z in lv:
        if z["pair"] in pakai or z["pair"] not in harga: continue
        px, hi, lo = harga[z["pair"]]; s = z["side"]; jr = (z["price"] - px) * s / z["a"]
        if (hi >= z["price"] if s > 0 else lo <= z["price"]) or not 0 <= jr <= X_KIRIM: continue
        C.append((jr, z["pair"], z))
    out = []
    for jr, p, z in sorted(C, key=lambda c: c[:2]):
        g = B.usd_dir(p, z["side"])
        if p in pakai or usd[g] >= 2 or len(pakai) >= 4: continue
        pakai.add(p); usd[g] += 1; siang = jam < 7 * 3600; s = z["side"]
        slm, tpm, be = (UK["slm"], UK["tpm"], UK["be"]) if siang else (SK["sl"], SK["tp"], 0.0)
        out.append(dict(pair=p, side=s, kind="stop", price=z["price"], sl=z["price"] - s * slm * z["a"], tp=z["price"] + s * tpm * z["a"], be=be,
                        strat="N3" if siang else "SUS", t=int(T), a=z["a"], jarak=round(float(jr), 4), px=float(harga[p][0])))
    return out


def day_kirim(data, d, sinyal):
    """Pengganti day() sejak MULAI_KIRIM: order = sinyal yang benar-benar dikirim (fx_sinyal.json), dilacak di candle H1."""
    out = dict(orders={"N3": {}, "SUS": {}, "B3": {}}, trades={"N3": [], "SUS": [], "B3": []}, raw_utama=[], kirim=True)
    Pm = {P.name: P for P in data}
    for x in sinyal:
        P = Pm.get(x["pair"])
        if P is None: continue
        o = B.order(P.name, x["strat"], x["side"], "stop", x["price"], x["sl"], x["tp"], x["t"] // 3600 * 3600, oco=(x["strat"], d)); o["be"] = x["be"]
        out["orders"][x["strat"]][P.name] = [o]
        for t in _sim(P, [o], d): out["trades"][x["strat"]].append(dict(t, t=max(int(t["t"]), int(x["t"]))))
    dasar = out["trades"]["N3"] + out["trades"]["SUS"]
    for P in data:
        lst = P7.bot3_gen(B3K, dasar)(P).get(d)
        if lst: out["orders"]["B3"][P.name] = lst; out["trades"]["B3"] += _sim(P, lst, d)
    return out


def all_days(data):
    """Seluruh trade (semua bot) untuk semua hari di data — untuk replay & riset."""
    days = sorted({int(x) for P in data for x in P.days})
    tr = []
    for d in days:
        r = day(data, d)
        for k, v in r["trades"].items(): tr += v
    return sorted(tr, key=lambda x: x["t"])


# ---------------- Label conviction (riset 24 Nov 2026, Dukascopy 2015-2026, semua bot) ----------------
# Skor = rezim tenang (ATR14/ATR100 D1 < 0,9) +1 · berlawanan tren besar (sisi vs close kemarin terhadap EMA200 D1) +1
#        · pair (EURUSD/USDJPY +1, USDCAD -1). HIGH >= 2 · MEDIUM 1 · LOW <= 0.
# R rata-rata/trade IS 2015-22 / OOS 2023-26: HIGH +0,24/+0,20 · MEDIUM +0,15/+0,04 · LOW +0,01/-0,04 (29% / 40% / 31% sinyal).
# Semua sinyal tetap sah; label hanya kualitas historis setup (sama seperti bot crypto).
CONV_PAIR = {"EURUSD": 1, "USDJPY": 1, "USDCAD": -1}


def conviction(P, d, side):
    idx, D = B.prev_daily(P); j = idx.get(d)
    if j is None or j < 210: return None, {}
    A, A100, E200 = B.atr(D), B.atr(D, 100), B.ema(D["c"], 200)
    f = dict(vol=round(float(A[j] / A100[j]), 3), tren200=side * (1 if D["c"][j] > E200[j] else -1), pair=CONV_PAIR.get(P.name, 0))
    s = (1 if f["vol"] < 0.9 else 0) + (1 if f["tren200"] == -1 else 0) + f["pair"]; f["skor"] = s
    return ("HIGH" if s >= 2 else "LOW" if s <= 0 else "MEDIUM"), f
