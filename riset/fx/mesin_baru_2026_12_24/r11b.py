"""R11B: aturan R11 B di bank baru. Aturan & gerbang: PRADAFTAR_R11B.md. python r11b.py [jadwal]"""
import sys, os; from alat import *; import r11
from r11 import geser, gabung, pf
D = lambda y, s: [f"{y}-{x}" for x in s.split()]
# BoC: siaran pers jadwal tahunan bankofcanada.ca (2005/08 .. 2015/07); jam 09:00 ET s.d. 2012, 10:00 ET sejak 23 Jan 2013 (siaran pers 5 Des 2012)
BOC = D(2006, "01-24 03-07 04-25 05-24 07-11 09-06 10-17 12-05") + D(2007, "01-16 03-06 04-24 05-29 07-10 09-05 10-16 12-04") + D(2008, "01-22 03-04 04-22 06-10 07-15 09-03 10-21 12-09") + D(2009, "01-20 03-03 04-21 06-04 07-21 09-10 10-20 12-08") \
    + D(2010, "01-19 03-02 04-20 06-01 07-20 09-08 10-19 12-07") + D(2011, "01-18 03-01 04-12 05-31 07-19 09-07 10-25 12-06") + D(2012, "01-17 03-08 04-17 06-05 07-17 09-05 10-23 12-04") + D(2013, "01-23 03-06 04-17 05-29 07-17 09-04 10-23 12-04") \
    + D(2014, "01-22 03-05 04-16 06-04 07-16 09-03 10-22 12-03") + D(2015, "01-21 03-04 04-15 05-27 07-15 09-09 10-21 12-02") + D(2016, "01-20 03-09 04-13 05-25 07-13 09-07 10-19 12-07")
# RBA: rba.gov.au/monetary-policy/int-rate-decisions/<tahun>; 14:30 Sydney sejak Feb 2008, sebelumnya 09:30 pagi berikutnya & hanya bila suku bunga berubah (mr-07-22; Annual Report 2008). 5 Des 2007 = pengumuman pertama tanpa perubahan, masih 09:30
RBA = D(2006, "05-03 08-02 11-08") + D(2007, "08-08 11-07 12-05") + D(2008, "02-05 03-04 04-01 05-06 06-03 07-01 08-05 09-02 10-07 11-04 12-02") + D(2009, "02-03 03-03 04-07 05-05 06-02 07-07 08-04 09-01 10-06 11-03 12-01") + D(2010, "02-02 03-02 04-06 05-04 06-01 07-06 08-03 09-07 10-05 11-02 12-07") \
    + D(2011, "02-01 03-01 04-05 05-03 06-07 07-05 08-02 09-06 10-04 11-01 12-06") + D(2012, "02-07 03-06 04-03 05-01 06-05 07-03 08-07 09-04 10-02 11-06 12-04") + D(2013, "02-05 03-05 04-02 05-07 06-04 07-02 08-06 09-03 10-01 11-05 12-03") + D(2014, "02-04 03-04 04-01 05-06 06-03 07-01 08-05 09-02 10-07 11-04 12-02") \
    + D(2015, "02-03 03-03 04-07 05-05 06-02 07-07 08-04 09-01 10-06 11-03 12-01") + D(2016, "02-02 03-01 04-05 05-03 06-07 07-05 08-02 09-06 10-04 11-01 12-06")
# SNB: tanggal dari snb.ch; jam resmi hanya ditemukan untuk 2000-2010 (SNB Working Paper 2020-01): 09:30 Zurich Jun & Des, 14:00 Mar & Sep -> 2011-2016 tidak dipakai
SNB = D(2006, "03-16 06-15 09-14 12-14") + D(2007, "03-15 06-14 09-13 12-13") + D(2008, "03-13 06-19 09-18 12-11") + D(2009, "03-12 06-18 09-17 12-10") + D(2010, "03-11 06-17 09-16 12-16")
BARU = dict(CAD=("America/Toronto", ("USDCAD", "CADJPY", "EURCAD", "GBPCAD"), [(d, "09:00" if d < "2013" else "10:00") for d in BOC]),
            AUD=("Australia/Sydney", ("AUDUSD", "AUDJPY", "EURAUD", "GBPAUD"), [(d, "09:30" if d < "2008" else "14:30") for d in RBA]),
            CHF=("Europe/Zurich", ("USDCHF", "GBPCHF", "CHFJPY", "AUDCHF"), [(d, "09:30" if d[5:7] in ("06", "12") else "14:00") for d in SNB]))
def dagang(u, h, a, b, tunda=0):
    T = []
    for m, (tz, PP, J) in BARU.items():
        for d, hm in J:
            t = int(pd.Timestamp(f"{d} {hm}", tz=tz).timestamp()); A, R = t - 900, t + 7200 + tunda
            if not a <= t < b: continue
            at = {p: P(p).D.atr0.get(R // HARI, np.nan) for p in PP}; k = lambda p: 1 if p[:3] == m else -1       # ATR hari UTC saat masuk
            g = float(np.mean([k(p) * (P(p).o[P(p).i(R)] - P(p).o[P(p).i(A)]) / at[p] for p in PP]))
            if not abs(g) >= u: continue
            z = gabung([z for z in (trade(P(p), R, int(np.sign(g)) * k(p), at[p], geser(R, h)) for p in PP) if z])
            if z: T.append(dict(z, m=m))
    return T
if __name__ == "__main__":
    if "jadwal" in sys.argv:
        for m, (_, _, J) in BARU.items(): print(m, len(J), {y: sum(d[:4] == str(y) for d, _ in J) for y in range(2006, 2017)}, "hari:", sorted({pd.Timestamp(d).day_name()[:3] for d, _ in J}))
        sys.exit()
    J = r11.jadwal(); Y = r11.muat(); VAR = {"B.25/24": (.25, 24), "B.25/8": (.25, 8), "B.25/72": (.25, 72), "B.50/24": (.5, 24)}
    for nm, (u, h) in VAR.items():
        T = dagang(u, h, *PILIH); L = r11.dagang("B", u, h, *PILIH, J, Y)
        for n2, X in ((f"BARU {nm}", T), (f"SEMUA {nm}", T + L)): s = lapor(n2, X); print(f"    PF {pf(X):.3f} stres {pf(X, 'rs'):.3f} avg stres {np.mean([z['rs'] for z in X]):+.3f} · {len(X) / 11:.1f}/thn · per bank:", {m: (sum(z['m'] == m for z in X), round(float(np.mean([z['r'] for z in X if z['m'] == m] or [np.nan])), 3)) for m in ("CAD", "AUD", "CHF", "USD", "EUR", "GBP")}, s["th"] if h == 24 and u == .25 else "")
