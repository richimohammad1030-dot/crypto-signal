"""Catatan BAYANGAN bot XAU (31 Okt 2026): putar ulang semua strategi menu pada data Setra sejak LIVE_START XAU dan bandingkan
dengan catatan live (gold_state.json hist). Dipakai riset Jumat (uji maju) untuk menilai bobot/penggantian strategi.
Menu: BASELINE (live, MR+K6+susulan sejak 6 Nov 2026), Tanpa susulan (MR+K6), MR saja, K6 saja, juara lama (OCO 2 sisi), PENANTANG (RSI2 kuantil 30% SL 2,5 TP 2R + K6 SL 1,25 tanpa TP).
Pemakaian: python riset/xau/bayangan.py <repo> <xau_setra.json> <xau_dukascopy.json>"""
import sys, os, json
import numpy as np
REPO, SETRA, DUKA = sys.argv[1:4]
sys.path.insert(0, REPO); sys.path.insert(0, os.path.join(REPO, "riset", "xau", "eksperimen"))
import audit_mesin as m, multi_mesin as mm, kesehatan
D = m.sambung(m.muat(DUKA), m.muat(SETRA))          # Dukascopy hanya untuk pemanasan indikator
A = np.array(m.atr(list(D[2]), list(D[3]), list(D[4]), 14)); F = m.fitur(D, A)
mulai = kesehatan.LIVE_START["xau"]
sig30 = mm.sinyal_mr(D, mr_buy=38.49, mr_sell=74.72)   # kuantil 30%/70% 2015-2021 (multi_setel.py)
import mesin_v2 as V2
_tab = {int(k): v for k, v in json.load(open(os.path.join(REPO, "gold_v2.json")))["tabel"].items()}
_E200 = np.array(__import__("gold_bot").ema(list(D[4]), 200))   # #90 (30 Nov 2026): EMA200 H1
MENU = {
    "LIVE v2 (sejak 30 Nov 2026)": V2.trades(D, A, F, tabel=_tab),
    "Mesin dasar (KOMBO SL 2,0, tanpa lapisan v2)": mm.baseline(D, A, F),
    "Tanpa susulan": mm.baseline(D, A, F, sus=False),
    "Tanpa kombinasi (hibrida 6 Nov)": mm.baseline(D, A, F, sig=mm.sinyal_hibrida(D)),
    "Tanpa hibrida (#40 saja)": mm.baseline(D, A, F, sig=mm.sinyal_mr(D)),
    "MR SELL lama 71,22 (sblm #40)": mm.baseline(D, A, F, sig=mm.sinyal_mr(D, mr_sell=71.22)),
    "Connors MA200 (#42)": mm.baseline(D, A, F, sig=mm.sinyal_connors(D, 200)),
    "Connors MA100 (#42)": mm.baseline(D, A, F, sig=mm.sinyal_connors(D, 100)),
    "Hibrida MA200 (#42b)": mm.baseline(D, A, F, sig=mm.sinyal_hibrida(D, 200)),
    "MR saja": mm.trades_mr(D, A),
    "K6 saja": mm.trades_k6(D, A, F),
    "Juara lama (OCO)": m.potong(m.replay(D, A=A)),
    "KANDIDAT X010 rezim (27 Nov)": __import__("kandidat_x010").trades(D, A, F),
    "KANDIDAT X010 + OCO adaptif (27 Nov)": __import__("kandidat_x010").trades_oco(D, A, F),
    "KANDIDAT #93v2 tanpa OCO (P 0,93)": __import__("kandidat_x010").trades_v2(D, A, F, oco=False),
    "KANDIDAT #93v2 + OCO adaptif": __import__("kandidat_x010").trades_v2(D, A, F, oco=True),
    "PERLU-DATA #90 v2 tanpa MR BUY lawan tren ATRrel 1-1,3 (30 Nov)": (lambda tr: [x for x in tr if not (
        x["strat"] == "MR" and x["d"] == 1 and x.get("ip") is not None and D[4][x["ip"]] < _E200[x["ip"]]
        and x["ip"] >= 480 and 1.0 <= A[x["ip"]] / A[x["ip"] - 480:x["ip"]].mean() < 1.3)])(V2.trades(D, A, F, tabel=_tab)),
    "PENANTANG": mm.baseline(D, A, F, sig=sig30, mr=mm.trades_mr(D, A, sig30, sl=2.5, tp=2), k6=mm.trades_k6(D, A, F, sl=1.25, tp=None)),
}
def _k133(mod="kandidat_133c", *lain):
    """Butuh riwayat sejak 2004 (tabel ambang rezim); D bayangan mulai 2015 -> sambung bibit 2004-2014."""
    import gzip
    L = np.array(json.load(gzip.open(os.path.join(REPO, "riset", "data", "xau_dukascopy_h1_2004_2014.json.gz"), "rt")), float); L = L[L[:, 0] < D[0][0]]
    P = [np.concatenate([L[:, k], np.asarray(D[k], float)]) for k in range(5)]
    AP = np.array(m.atr(list(P[2]), list(P[3]), list(P[4]), 14)); return __import__(mod).trades(P, AP, m.fitur(P, AP), m.wib(mulai).year, *(lain or (INF,)))
INF = {}                                              # 22 Des 2026: uji maju #133c (T1-T8 lolos WF; T9 menunggu data baru)
try: MENU["KANDIDAT #133c WF tahan-stres + monitor + risiko ex-ante (uji maju sejak 22 Des)"] = _k133()
except Exception as e: print("KANDIDAT #133c GAGAL dihitung:", repr(e)[:200])
try: MENU["KANDIDAT XAU-T8 (T1-T8 lolos di Dukascopy, sumber ke-2 gagal T7; uji maju sejak 23 Des)"] = _k133("kandidat_xau_t8", None)
except Exception as e: print("KANDIDAT XAU-T8 GAGAL dihitung:", repr(e)[:200])
print(f"Sejak {m.wib(mulai):%d %b %Y} (biaya 0,40 USD/trade):")
for nm, tr in MENU.items():
    tr = [x for x in tr if x["t0"] >= mulai]; r = m.net(tr)
    print(f"  {nm:<18} trade {len(tr):>3} · win {np.mean(r > 0)*100 if len(r) else 0:4.0f}% · total {r.sum() if len(r) else 0:+6.2f}R")
maju = m.ts("2026-12-22")
for nm in [k for k in MENU if k.startswith(("LIVE", "KANDIDAT #133c", "KANDIDAT XAU-T8"))]:
    # XAU-T8: setelan dipilih ulang 22 Des sore dgn data 2023 yang sudah diperbaiki -> uji maju dihitung sejak 23 Des
    mj = m.ts("2026-12-23") if "T8" in nm else maju; tr = [x for x in MENU[nm] if x["t0"] >= mj]; r = m.net(tr); print(f"  UJI MAJU sejak {m.wib(mj):%d} Des · {nm[:16]:<16} trade {len(tr):>3} · total {r.sum() if len(r) else 0:+6.2f}R")
if INF: print("  #133c pilihan & risiko per tahun:", {k: v for k, v in INF.items() if k >= m.wib(mulai).year})
hist = [h for h in json.load(open(os.path.join(REPO, "gold_state.json"))).get("hist", []) if h[2] >= mulai]
print(f"  {'LIVE (catatan bot)':<18} trade {len(hist):>3} · total kotor {sum(h[6] for h in hist):+6.2f}R")
