"""#136 (19 Des 2026 pagi, sesi direktur). Kandidat sumber edge baru tak berkorelasi untuk T9 XAU (lihat #135a: butuh Sharpe
>= +-1 pada vol 0,5x). Data perak tidak bisa diunduh di sesi ini (host Dukascopy diblok proxy) -> cari di XAU sendiri, dalam
jendela tetap 07:00-23:00 WIB.
Literatur: efek pergantian bulan (turn-of-the-month, Lakonishok & Smidt 1988; Ariel 1987) dan arus dana awal bulan; untuk emas
dilaporkan positif di beberapa studi musiman emas (mis. Baur 2013 "The autumn effect of gold" untuk musiman, Qi & Wang 2013 TOM komoditas).
Pra-registrasi (ditetapkan sebelum dijalankan):
 TOM: hari dagang terakhir bulan + 3 hari dagang pertama bulan berikut, BUY di open 07:00 WIB (candle 00 UTC), tutup 23:00 WIB
 (close candle 15 UTC), biaya 0,40 USD/trade, R = gerak / (ATR H1 x 4). Tanpa SL/TP (risiko harian dibatasi jendela).
 Gerbang layar: Sharpe tahunan (per hari kalender bisnis) >= 0,5 di 2005-2014 DAN 2015-2026, korelasi harian dengan juara v2 |rho| < 0,3.
 Hanya bila lolos layar -> diuji sebagai sleeve di atas #133c (P_rasio). Tidak ada varian lain (jumlah hari, arah) di sesi ini."""
import sys, os, datetime as dt, numpy as np
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path[:0] = [f"{REPO}/riset", f"{REPO}/riset/massal"]
import xau as B, signifikansi as S
D, A, F = B.muat(None); T, O, H, L, C = D
hari = {}
for i, t in enumerate(T):
    d = dt.datetime.fromtimestamp(t, dt.timezone.utc)
    if d.hour == 0: hari.setdefault(d.date(), {})["o"] = (O[i], A[i])
    if d.hour == 15: hari.setdefault(d.date(), {})["c"] = C[i]
tgl = sorted(k for k, v in hari.items() if "o" in v and "c" in v and k.weekday() < 5)
bulan = {}
for k in tgl: bulan.setdefault((k.year, k.month), []).append(k)
kb = sorted(bulan); pilih = set()
for a, b in zip(kb, kb[1:]):
    pilih.add(bulan[a][-1]); pilih.update(bulan[b][:3])
R = {}
for k in tgl:
    (o, at), c = hari[k]["o"], hari[k]["c"]
    if at > 0: R[k] = (c - o - (B.BIAYA if k in pilih else 0)) / (at * 4) if k in pilih else 0.0
j = B.ke_inti(B.Mesin(D, A, F).trades())
jh = {}
for x in j:
    d = dt.datetime.fromtimestamp(x["t1"], dt.timezone.utc).date(); jh[d] = jh.get(d, 0) + x["r"]
def stat(a0, a1):
    ks = [k for k in tgl if a0 <= k.year <= a1 and k in R]
    s = np.array([R[k] for k in ks]); n = sum(1 for k in ks if k in pilih)
    sh = s.mean() / s.std() * np.sqrt(252) if s.std() > 0 else 0
    rho = np.corrcoef(s, [jh.get(k, 0) for k in ks])[0, 1]
    tr = np.array([R[k] for k in ks if k in pilih])
    return f"{a0}-{a1}: trade {n} ({n/(a1-a0+1):.0f}/thn) WR {np.mean(tr>0):.0%} rata {tr.mean():+.3f}R Sharpe {sh:+.2f} rho juara {rho:+.2f}"
print(stat(2005, 2014)); print(stat(2015, 2026))
print("per tahun R:", {y: round(sum(R[k] for k in tgl if k.year == y and k in pilih), 1) for y in range(2005, 2027)})
