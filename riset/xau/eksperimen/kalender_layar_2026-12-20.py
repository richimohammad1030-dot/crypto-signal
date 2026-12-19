"""#139 + #140 (20 Des 2026 dini hari, sesi direktur). Dua ide kalender literatur sebagai sleeve T9 XAU (#135a: butuh Sharpe >= +-1),
dalam jendela tetap 07:00-23:00 WIB, sedikit trade.
 #139 JUMAT-BUY: BUY tiap Jumat 07:00-23:00 WIB [lit: permintaan lindung nilai akhir pekan; efek hari dalam minggu emas, mis. Ma 1986,
      Blose & Gondhalekar 2013 "Weekend gold"].
 #140 PRA-LIBUR AS: BUY pada hari dagang terakhir sebelum libur besar AS (Tahun Baru, MLK, Presidents, Memorial, 4 Juli, Labor,
      Thanksgiving, Natal; Good Friday tidak dihitung) [lit: efek pra-libur, Ariel 1990; Lakonishok & Smidt 1988].
Pra-registrasi: masuk candle 00 UTC, tutup close candle 15 UTC, biaya 0,40 USD/trade, R = gerak/(ATR H1 x 4). Gerbang layar = #136
(Sharpe >= 0,5 di 2005-14 DAN 2015-26, |rho| juara < 0,3). Tanpa varian lain."""
import sys, os, datetime as dt, numpy as np
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path[:0] = [f"{REPO}/riset", f"{REPO}/riset/massal"]
import xau as B
D, A, F = B.muat(None); T, O, H, L, C = D
hari = {}
for i, t in enumerate(T):
    d = dt.datetime.fromtimestamp(t, dt.timezone.utc)
    if d.hour == 0: hari.setdefault(d.date(), {})["o"] = (O[i], A[i])
    if d.hour == 15: hari.setdefault(d.date(), {})["c"] = C[i]
tgl = sorted(k for k, v in hari.items() if "o" in v and "c" in v and k.weekday() < 5 and v["o"][1] > 0)
def nth(y, m, wd, n):
    d = dt.date(y, m, 1); d += dt.timedelta((wd - d.weekday()) % 7); return d + dt.timedelta(7 * (n - 1))
def last(y, m, wd):
    d = dt.date(y, m + 1, 1) - dt.timedelta(1) if m < 12 else dt.date(y, 12, 31); return d - dt.timedelta((d.weekday() - wd) % 7)
libur = set()
for y in range(2004, 2028):
    libur |= {dt.date(y, 1, 1), nth(y, 1, 0, 3), nth(y, 2, 0, 3), last(y, 5, 0), dt.date(y, 7, 4), nth(y, 9, 0, 1), nth(y, 11, 3, 4), dt.date(y, 12, 25)}
st = set(tgl); pra = set()
for h in libur:
    d = h - dt.timedelta(1)
    while d not in st and d > h - dt.timedelta(6): d -= dt.timedelta(1)
    if d in st: pra.add(d)
j = B.ke_inti(B.Mesin(D, A, F).trades()); jh = {}
for x in j:
    d = dt.datetime.fromtimestamp(x["t1"], dt.timezone.utc).date(); jh[d] = jh.get(d, 0) + x["r"]
def uji(nama, pilih):
    R = {k: ((hari[k]["c"] - hari[k]["o"][0] - B.BIAYA) / (hari[k]["o"][1] * 4) if k in pilih else 0.0) for k in tgl}
    out = [nama]
    for a0, a1 in ((2005, 2014), (2015, 2026)):
        ks = [k for k in tgl if a0 <= k.year <= a1]; s = np.array([R[k] for k in ks]); tr = np.array([R[k] for k in ks if k in pilih])
        rho = np.corrcoef(s, [jh.get(k, 0) for k in ks])[0, 1]
        out.append(f"{a0}-{a1}: n {len(tr)} WR {np.mean(tr>0):.0%} rata {tr.mean():+.3f}R Sharpe {s.mean()/s.std()*np.sqrt(252):+.2f} rho {rho:+.2f}")
    print(" | ".join(out))
uji("#139 JUMAT-BUY", {k for k in tgl if k.weekday() == 4})
uji("#140 PRA-LIBUR AS", pra)
