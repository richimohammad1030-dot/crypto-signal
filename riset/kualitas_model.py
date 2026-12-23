"""Pengukur kualitas model (pemilik, 24 Des 2026: "riset jalan terus, modelnya harus semakin baik"). Dijalankan tiap saringan massal, tanpa token.
Menggabungkan trade mesin LIVE keempat bot (dan versi uji XAU-T8) sebagai SATU modal, sejak 2022, lalu menulis riset/kualitas.json.
Angka = simulasi dari sejarah, bukan janji. Kalibrasi TETAP supaya bulan ke bulan sebanding:
  FX dipotong 0,035R/trade (H1 → M5), swing 0,0516R (daftar koin → sesuai masanya), intraday 0,0275R (idem). XAU-T8 memakai setelan yang dipilih dari
  data yang sama, jadi optimistis. Drawdown dari trade tertutup (posisi mengambang tidak dihitung).
Pemakaian: python riset/kualitas_model.py <data_dir>"""
import datetime as dt, importlib, json, os, sys
import numpy as np, pandas as pd

D = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(D); sys.path[:0] = [REPO, D, os.path.join(D, "massal"), os.path.join(REPO, "forex_major"), os.path.join(D, "xau", "eksperimen")]
AWAL = "2022-01-01"; BERKAS = os.path.join(D, "kualitas.json")
RISIKO = dict(xau=.5, fx=.75, crypto=.8, intraday=1.0); POTONG = dict(xau=0.0, fx=.035, crypto=.0516, intraday=.0275)      # risiko live, % per trade


def harian(tr, risiko, potong, akhir):
    s = pd.Series([(float(x["r"]) - potong) * risiko / 100 for x in tr], index=pd.to_datetime([int(x["t1"]) for x in tr], unit="s") + pd.Timedelta(hours=7))
    return s.groupby(s.index.floor("D")).sum().reindex(pd.date_range(AWAL, akhir), fill_value=0.0)


def dd(d): e = np.cumprod(1 + d.values); return float((1 - e / np.maximum(np.maximum.accumulate(e), 1)).max())


def nilai(d):
    """d = hasil harian gabungan (pecahan modal)."""
    m = (1 + d).groupby(d.index.to_period("M")).prod() - 1; q = (1 + d).groupby(d.index.to_period("Q")).prod() - 1; lo, hi = .05, 20.0
    for _ in range(40):                                             # pengali risiko yang membuat drawdown tepat 30% (batas pemilik)
        k = (lo + hi) / 2; lo, hi = (lo, k) if (d * k).min() <= -.9 or dd(d * k) > .30 else (k, hi)
    g = lambda x: float((np.prod(1 + x.values)) ** (30.4375 / len(x)) - 1) * 100
    return dict(sharpe=round(float(d.mean() / d.std() * 365 ** .5), 2), per_bulan=round(g(d), 2), dd=round(dd(d) * 100, 1), per_bulan_dd30=round(g(d * lo), 2),
                bulan_rugi=round(float((m < 0).mean()) * 100), kuartal_rugi=round(float((q < 0).mean()) * 100), bulan_terburuk=round(float(m.min()) * 100, 1))


def utama(data_dir):
    akhir = pd.Timestamp(dt.datetime.now(dt.timezone.utc).date()); H = {}
    for b in RISIKO:
        M = importlib.import_module(b); H[b] = harian(M.juara(M.Mesin(*M.muat(data_dir)))[1], RISIKO[b], POTONG[b], akhir)
    import xau as X, kandidat_xau_t8 as T
    t8 = harian([dict(r=x["R"], t1=x["t1"]) for x in T.trades(*X.muat(data_dir), 2022)], .5, 0.0, akhir)                       # R versi ini × 0,5 = % modal (risiko nyata maks 1,0%)
    baris = dict(tanggal=(dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=7)).date().isoformat(), live=nilai(sum(H.values())), uji=nilai(H["fx"] + H["crypto"] + H["intraday"] + t8),
                 cent=nilai(t8 + H["fx"]), tanpa_fx=nilai(H["crypto"] + H["intraday"] + t8), bot={b: nilai(h) for b, h in H.items()})
    try: R = json.load(open(BERKAS, encoding="utf-8"))
    except Exception: R = dict(_catatan="Dibuat otomatis oleh riset/kualitas_model.py. live = 4 mesin live digabung; uji = XAU diganti XAU-T8; cent = XAU-T8 + FX saja.", riwayat=[])
    R["riwayat"] = [x for x in R["riwayat"] if x["tanggal"] != baris["tanggal"]] + [baris]
    json.dump(R, open(BERKAS, "w", encoding="utf-8"), ensure_ascii=False, indent=1); print(json.dumps(baris, ensure_ascii=False))


if __name__ == "__main__": utama(sys.argv[1])
