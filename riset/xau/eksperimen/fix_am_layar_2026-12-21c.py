"""#146 (21 Des 2026 sore, sesi direktur). FIX EMAS AM London (10:30 waktu London) sebagai sleeve T9 XAU, dalam jendela 07-23 WIB.
[lit] Krohn, Mueller & Whelan (J. Finance 2024) harga cenderung turun menjelang fix; X022 sudah menguji fix FX 16:00 dan fix emas PM,
AM belum. Pra-registrasi: SELL di open candle H1 yang memuat jam sebelum fix (09:00 UTC musim dingin London / 08:00 UTC musim panas,
DST Eropa: Minggu terakhir Maret-Oktober), tutup di close candle itu. Biaya 0,40 USD, R = gerak/(ATR H1 x 4). Gerbang layar #136
(Sharpe >= 0,5 di 2005-14 DAN 2015-26, |rho| < 0,3). Arah sebaliknya hanya dilaporkan (cermin, bukan hipotesis)."""
import sys, os, datetime as dt, numpy as np
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path[:0] = [f"{REPO}/riset", f"{REPO}/riset/massal"]
import xau as B
D, A, F = B.muat(None); T, O, H, L, C = D
def mgu_akhir(y, m):
    d = dt.date(y, m + 1, 1) - dt.timedelta(1); return d - dt.timedelta((d.weekday() - 6) % 7)
R, Rm = {}, {}
for i, t in enumerate(T):
    d = dt.datetime.fromtimestamp(t, dt.timezone.utc)
    if d.weekday() > 4 or A[i] <= 0: continue
    musim_panas = mgu_akhir(d.year, 3) <= d.date() < mgu_akhir(d.year, 10)
    if d.hour == (8 if musim_panas else 9):
        g = C[i] - O[i]; R[d.date()] = (-g - B.BIAYA) / (A[i] * 4); Rm[d.date()] = (g - B.BIAYA) / (A[i] * 4)
j = B.ke_inti(B.Mesin(D, A, F).trades()); jh = {}
for x in j:
    dd = dt.datetime.fromtimestamp(x["t1"], dt.timezone.utc).date(); jh[dd] = jh.get(dd, 0) + x["r"]
for nm, X in (("#146 SELL jelang fix AM", R), ("cermin BUY", Rm)):
    out = [nm]
    for a0, a1 in ((2005, 2014), (2015, 2026)):
        ks = sorted(k for k in X if a0 <= k.year <= a1); s = np.array([X[k] for k in ks])
        rho = np.corrcoef(s, [jh.get(k, 0) for k in ks])[0, 1]
        out.append(f"{a0}-{a1}: n {len(s)} WR {np.mean(s>0):.0%} rata {s.mean():+.4f}R Sharpe {s.mean()/s.std()*np.sqrt(252):+.2f} rho {rho:+.2f}")
    print(" | ".join(out))
