"""#137 (19 Des 2026 siang, sesi direktur). Kandidat sumber edge tak berkorelasi untuk T9 XAU (#135a: butuh Sharpe >= +-1 pada vol 0,5x),
dalam jendela tetap 07:00-23:00 WIB.
Literatur: pembalikan jangka pendek mingguan di komoditas/futures (mis. Bianchi, Drew & Fan 2015 "Commodities momentum: a behavioral
perspective"; pembalikan mingguan klasik Lehmann 1990 di saham).
Pra-registrasi (ditetapkan sebelum dijalankan):
 BALIK-MGG: arah minggu ini = lawan tanda return minggu lalu (open 07:00 WIB hari dagang pertama -> close 23:00 WIB hari dagang terakhir).
 Tiap hari dagang minggu ini: masuk 07:00 WIB (candle 00 UTC) ke arah itu, tutup 23:00 WIB (close candle 15 UTC), biaya 0,40 USD/trade,
 R = gerak / (ATR H1 x 4). Arah kebalikan (momentum mingguan) dilaporkan sebagai cermin, BUKAN hipotesis kedua (tidak dihitung lolos).
 Gerbang layar sama dengan #136: Sharpe >= 0,5 di 2005-2014 DAN 2015-2026, |rho| harian vs juara v2 < 0,3. Hanya bila lolos -> sleeve #133c."""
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
mg = {}
for k in tgl: mg.setdefault(k.isocalendar()[:2], []).append(k)
km = sorted(mg); arah = {}
for a, b in zip(km, km[1:]):
    ret = hari[mg[a][-1]]["c"] - hari[mg[a][0]]["o"][0]
    for k in mg[b]: arah[k] = -1.0 if ret > 0 else 1.0
R = {k: (arah[k] * (hari[k]["c"] - hari[k]["o"][0]) - B.BIAYA) / (hari[k]["o"][1] * 4) for k in tgl if k in arah}
Rm = {k: (-arah[k] * (hari[k]["c"] - hari[k]["o"][0]) - B.BIAYA) / (hari[k]["o"][1] * 4) for k in tgl if k in arah}
j = B.ke_inti(B.Mesin(D, A, F).trades()); jh = {}
for x in j:
    d = dt.datetime.fromtimestamp(x["t1"], dt.timezone.utc).date(); jh[d] = jh.get(d, 0) + x["r"]
def stat(R, a0, a1):
    ks = [k for k in tgl if a0 <= k.year <= a1 and k in R]; s = np.array([R[k] for k in ks])
    rho = np.corrcoef(s, [jh.get(k, 0) for k in ks])[0, 1]
    return f"{a0}-{a1}: trade {len(ks)} WR {np.mean(s>0):.0%} rata {s.mean():+.3f}R Sharpe {s.mean()/s.std()*np.sqrt(252):+.2f} rho juara {rho:+.2f}"
for nm, X in (("BALIK-MGG", R), ("cermin momentum", Rm)):
    print(nm, "|", stat(X, 2005, 2014), "|", stat(X, 2015, 2026))
print("BALIK per tahun R:", {y: round(sum(v for k, v in R.items() if k.year == y), 1) for y in range(2005, 2027)})
