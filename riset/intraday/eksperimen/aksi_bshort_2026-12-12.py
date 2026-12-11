"""ATURAN H (12 Des 2026): B-short live rugi 2 minggu berturut (W49 -2,41R, W50 -0,76R) + SL B-short 5x dalam 7 hari
(3 LONJAKAN pasar 6 Des 19:45 = BTC/ETH/BNB serentak, 2 CELAH 7 Des = ETH/BTC isi candle yang sama 09:00).
Audit: (1) seberapa sering B-short rugi 2 minggu berturut di backtest (di luar rentang?); (2) pola bersama 5 SL = KLASTER:
beberapa B-short koin besar berkorelasi terisi pada candle/jam yang sama -> satu gerakan pasar = beberapa SL.
AKSI diuji (pra-daftar, sebelum run):
  H1 klaster: B-short yang terisi saat sudah ada >= K B-short lain terbuka -> bobot w (K 1/2/3, w 0/0,25/0,5).
  H2 adaptif: B-short dikecilkan ke w setelah modul B-short rugi N minggu ISO berturut (N 2/3, w 0,5/0) sampai minggu plus berikutnya.
Uji: replay bot-list (juara v3 + I-51 = versi milestone), bobot pasca-trade (w > 0 tepat; w = 0 saringan kasar), WF berlabuh sama
dengan 5 Des (pilih <=2021/<=2023/<=2025, skor -tahun minus lalu %/thn/DD), P_rasio vs milestone + stres -0,03R. Gerbang 0,90.
python3 riset/intraday/eksperimen/aksi_bshort_2026-12-12.py . /tmp/data
"""
import sys, os, importlib.util, datetime as dt, collections, itertools
REPO = sys.argv[1]; sys.path.insert(0, os.path.join(REPO, "riset", "massal")); sys.path.insert(0, os.path.join(REPO, "riset")); sys.path.insert(0, REPO)
import intraday as B, inti, numpy as np, signifikansi as SG
sp = importlib.util.spec_from_file_location("u", os.path.join(REPO, "riset/intraday/massal/keluarga_usulan.py")); U = importlib.util.module_from_spec(sp); sp.loader.exec_module(U)
M = B.Mesin(*B.muat(sys.argv[2]))
tr = U._trade_lengkap(M); rv = U._rev_i51(M, tr)
base = sorted(U._ke_inti(tr, lambda o: 1.0) + rv, key=lambda x: x["t1"])
isbs = lambda o: o["m"] != "A" and o["d"] == -1
wk = lambda t: tuple(dt.datetime.fromtimestamp(int(t), dt.timezone.utc).isocalendar()[:2])

# ---- audit 1: minggu B-short
W = collections.defaultdict(float); N = collections.Counter()
for o in tr:
    if isbs(o): W[wk(o["t_exit"])] += o["R"]; N[wk(o["t_exit"])] += 1
ks = sorted(W); runs = 0; tot = 0
for a, b in zip(ks, ks[1:]):
    tot += 1; runs += (W[a] < 0 and W[b] < 0)
bs = [o for o in tr if isbs(o)]
r = np.array([o["R"] for o in bs]); print(f"B-short backtest bot-list: {len(bs)} trade, R/trade {r.mean():+.3f}, WR {np.mean(r>0):.1%}, SL {np.mean([o['why']=='SL' for o in bs]):.1%}")
print(f"minggu ber-B-short {len(ks)}; pasangan minggu berurutan dua-duanya minus {runs}/{tot} = {runs/max(tot,1):.1%}")
print("2 minggu live terakhir: 8 trade -3,17R; peluang backtest jumlah 8 trade B-short berurutan <= -3,17R:",
      round(float(np.mean([r[i:i+8].sum() <= -3.17 for i in range(len(r) - 8)])), 3))
# klaster: berapa B-short lain terbuka saat isi
op = sorted(bs, key=lambda o: o["t_fill"])
def terbuka(o): return sum(1 for x in op if x is not o and x["t_fill"] <= o["t_fill"] < x["t_exit"])
KL = {id(o): terbuka(o) for o in op}
for k in range(0, 5):
    g = [o for o in op if (KL[id(o)] == k if k < 4 else KL[id(o)] >= 4)]
    if g:
        rr = np.array([o["R"] for o in g]); print(f"  B-short isi saat {k}{'+' if k==4 else ''} B-short lain terbuka: n {len(g)} R/tr {rr.mean():+.3f} SL {np.mean([o['why']=='SL' for o in g]):.1%}")

# ---- aksi
V = {}
for K, w in itertools.product((1, 2, 3), (0.0, 0.25, 0.5)):
    V[f"H1 klaster K{K} w{w}"] = sorted(U._ke_inti(tr, lambda o, K=K, w=w: (w if isbs(o) and KL[id(o)] >= K else 1.0)) + rv, key=lambda x: x["t1"])
for Nn, w in itertools.product((2, 3), (0.0, 0.5)):
    # status adaptif per minggu dari minggu-minggu SEBELUMNYA (tanpa lihat masa depan)
    kecil = {}; streak = 0
    allw = sorted(set(ks) | {wk(o["t_fill"]) for o in bs})
    for x in allw:
        kecil[x] = streak >= Nn
        if x in W: streak = streak + 1 if W[x] < 0 else 0
    V[f"H2 adaptif N{Nn} w{w}"] = sorted(U._ke_inti(tr, lambda o, k=kecil, w=w: (w if isbs(o) and k.get(wk(o["t_fill"]), False) else 1.0)) + rv, key=lambda x: x["t1"])
ts = lambda y: int(dt.datetime(y, 1, 1, tzinfo=dt.timezone.utc).timestamp())
def skor(t, a, b, stres=0.0):
    tt = [dict(x, r=x["r"] - stres) for x in t]; h = inti.nilai(tt, B.RISIKO, a, b, B.MINGGU_MIN)
    return (-len(h["minus"]), h["persen"] / h["dd"]) if h else (-99, 0)
def ring(u):
    rr = np.array([x[1] for x in u]); yrs = sorted({dt.datetime.utcfromtimestamp(x[0]).year for x in u})
    per = {y: round(sum(x[1] for x in u if dt.datetime.utcfromtimestamp(x[0]).year == y), 1) for y in yrs}
    eq = np.cumsum(rr); return per, round(float(np.max(np.maximum.accumulate(eq) - eq)), 1), round(float(rr.sum()), 1)
h = inti.nilai(base, B.RISIKO, "2020-03-01", None, B.MINGGU_MIN); print("milestone semua:", {k: h[k] for k in ("persen", "dd", "minus")})
for nm, t in V.items():
    h = inti.nilai(t, B.RISIKO, "2020-03-01", None, B.MINGGU_MIN)
    print(f"  {nm}: %/thn {h['persen']:.1f} DD {h['dd']:.1f} rasio {h['persen']/h['dd']:.2f} minus {h['minus']}")
for stres in (0.0, 0.03):
    uj, up, pilih = [], [], []
    for y_sel, (y0, y1) in ((2021, (2022, 2024)), (2023, (2024, 2026)), (2025, (2026, 2028))):
        best = max(V, key=lambda n: skor(V[n], "2020-03-01", f"{y_sel+1}-01-01", stres)); pilih.append(best)
        f = lambda t: [(int(x["t1"]), float(x["r"]) - stres) for x in t if ts(y0) <= x["t1"] < ts(y1)]
        uj += f(base); up += f(V[best])
    p = SG.banding(uj, up, sims=3000)
    print(f"WF stres {stres}: pilihan {pilih}\n  milestone {ring(uj)}\n  pilihan   {ring(up)}\n  P {({k: round(v, 3) for k, v in p.items() if k.startswith('P_')})}")
