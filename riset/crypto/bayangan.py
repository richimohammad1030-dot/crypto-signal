"""BAYANGAN bot crypto swing (11 Nov 2026, padanan riset/xau/bayangan.py): putar ulang menu aturan pada data final sejak versi live
(kesehatan.LIVE_START crypto) dan bandingkan dengan catatan live (jurnal/crypto-*.json). Penilaian strategi hanya dari akumulasi
>= 4-8 minggu (swing ±7 trade/minggu). Funding = sumber bot live (Hyperliquid dulu). R bersih skenario REAL + R kotor.
Menu: BASELINE (v2 live) · tanpa cut-loss stagnan · tanpa TP 25% · v1 (tanpa keduanya) · #19 risiko SELL 0,5% · LOW risiko 1/2.
Tambah penantang yang berstatus uji-maju ke MENU. Pemakaian: python riset/crypto/bayangan.py <repo> <data_dir>"""
import glob, json, os, sys
import numpy as np, pandas as pd
REPO, DATA_DIR = sys.argv[1], sys.argv[2]
sys.argv = sys.argv[:3]
sys.path.insert(0, os.path.join(REPO, "riset", "crypto", "eksperimen")); sys.path.insert(0, REPO)
import tahap0_semua_tahun as t0, kesehatan
rp = t0.rp; rp.load(REPO, DATA_DIR); sb = rp.sb
mulai = kesehatan.LIVE_START["crypto"]
t0.lengkapi_hl(mulai - 10 * 86400)
ASLI = dict(STAG_DAYS=sb.STAG_DAYS, TP1_FRAC=sb.TP1_FRAC, TP1_R=sb.TP1_R)


def jalan(**ubah):
    for k, v in {**ASLI, **ubah}.items(): setattr(sb, k, v)
    df = t0.add_costs(t0.run_replay(fund_fn=t0.funding_hl_dulu)[0])
    for k, v in ASLI.items(): setattr(sb, k, v)
    return df


base = jalan()
lab = lambda r: sb.conviction(rp.DATA, r.coin, (int(r.t_fill) // 14400) * 14400 - 3600, r.d, r.e, r.sl0) or "NA"
skala = lambda df, w: df.assign(R_REAL=df.R_REAL * w, R_KOTOR=df.R_KOTOR * w)
MENU = {"BASELINE (v2 live)": base,
        "Tanpa stagnan": jalan(STAG_DAYS=1e9),
        "Tanpa TP 25%": jalan(TP1_FRAC=0.0),
        "v1 (tanpa keduanya)": jalan(STAG_DAYS=1e9, TP1_FRAC=0.0),
        "#19 SELL 0,5%": skala(base, np.where(base.d == -1, 0.5, 1.0))}
b2 = base[base.t_exit >= mulai].copy()
# KANDIDAT (ATURAN_BERSAMA E.3, maks 3): dinilai HANYA pada trade yang dibuka sejak tanggal masuk
import revenge as _rv


def jalan_rev(cfg):
    _rv.pasang(sb, cfg)
    try:
        return jalan()
    finally:
        _rv.lepas()


KANDIDAT = {"K1 T7 TP67%@0,4R": ("2026-11-27", jalan(TP1_R=0.4, TP1_FRAC=0.67)),   # 27 Nov: WF P_rasio 0,64, runtun 9, 7/7 target
            # 1 Des: REVENGE searah (ATURAN J) setelah SL penuh, 3 hari, STOP di high/low 72 candle, SL 8 ATR; WF P_rasio 0,67
            "K2 revenge searah 72 W3": ("2026-12-01", jalan_rev(dict(rev=dict(arah="searah", lvl="72", k=8, W=3))))}
# 3 Des 2026 (sesi dorong milestone): K3 = K2 + MANAJEMEN KELUAR T7 (riset/massal/t7_overlay.py): setelah +0,2R SL dikunci di +0,2R
# (mulai candle berikutnya, candle isi tidak dipakai), 50% ditutup di +1R, jeda setelah 3 kalah (sampai trade bayangan menang).
# WF 2022-26: WR 76%, PF 2,33, DD 8,0%, runtun 6, 0 tahun minus, P_rasio 1,00 (stres 1,00) — riset/crypto/eksperimen/t7_keluar_wf_2026-12-03.py
sys.path.insert(0, os.path.join(REPO, "riset", "massal"))
import t7_overlay as _T7, inti as _inti
_K = {}
def _jalur(x):
    c = x["koin"]
    if c not in _K: _K[c] = np.array(json.load(open(os.path.join(DATA_DIR, "klines", f"{c}.json"))), float)
    a = _K[c]; T = a[:, 0].astype(np.int64); i0 = np.searchsorted(T, x["t0"]); i1 = np.searchsorted(T, x["t1"])
    sl_ = slice(i0, max(i1, i0 + 1)); return T[sl_], a[sl_, 1], a[sl_, 2], a[sl_, 3], a[sl_, 4]
def k3(df):
    tr = [dict(t0=int(r.t_fill), t1=int(r.t_exit), r=float(r.R_REAL), koin=r.coin, e=float(r.e), d=int(r.d), r0=float(r.r0), i=i)
          for i, r in enumerate(df.itertuples())]
    tr = _inti.jeda_beruntun(_T7.lapis(tr, _jalur, 0.2, 0.2, 1.0, 0.5), 3)
    out = df.iloc[[x["i"] for x in tr]].copy()
    out["R_REAL"] = [x["r"] for x in tr]; out["R_KOTOR"] = out["R_REAL"]; out["t_exit"] = [x["t1"] for x in tr]
    return out
KANDIDAT["K3 K2 + keluar T7 (b0,2 p1 f0,5 jeda3)"] = ("2026-12-03", k3(KANDIDAT["K2 revenge searah 72 W3"][1]))
MENU["LOW risiko 1/2"] = skala(base, np.where([lab(r) == "LOW" if r.t_exit >= mulai else False for r in base.itertuples()], 0.5, 1.0))
live = []
for f in sorted(glob.glob(os.path.join(REPO, "jurnal", "crypto-*.json"))): live += json.load(open(f))
live = [x for x in live if x["t1"] >= mulai]
wib = lambda t: pd.to_datetime(t + 7 * 3600, unit="s").strftime("%d %b %Y")
print(f"Sejak {wib(mulai)} (data s.d. {wib(base.t_exit.max())}), R per 1R risiko:")
for nm, df in MENU.items():
    d = df[df.t_exit >= mulai]
    print(f"  {nm:<20} trade {len(d):>3} · win {np.mean(d.R_KOTOR > 0) * 100 if len(d) else 0:3.0f}% · kotor {d.R_KOTOR.sum():+6.2f}R · bersih {d.R_REAL.sum():+6.2f}R")
print(f"  {'LIVE (jurnal bot)':<20} trade {len(live):>3} · win {np.mean([x['R'] > 0 for x in live]) * 100:3.0f}% · kotor {sum(x['R'] for x in live):+6.2f}R")
for nm, (tgl, df) in KANDIDAT.items():
    t_in = pd.Timestamp(tgl, tz="Asia/Jakarta").timestamp()
    d, j = df[df.t_fill >= t_in], base[base.t_fill >= t_in]
    print(f"  KANDIDAT {nm} sejak {tgl}: trade {len(d)} · win {np.mean(d.R_REAL > 0) * 100 if len(d) else 0:3.0f}% · bersih {d.R_REAL.sum():+6.2f}R"
          f" · juara pada periode sama: trade {len(j)} · bersih {j.R_REAL.sum():+6.2f}R")
