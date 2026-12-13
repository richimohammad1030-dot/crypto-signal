"""#123 SUMBER EDGE BARU (T1 2018-21) — MOMENTUM INTRADAY [lit] Gao, Han, Li & Zhou (2018) "Market intraday momentum", JFE 129(2);
untuk komoditas lihat juga Elaut, Frömmel & Lampaert (2018) "Intraday momentum in FX markets", JFM. Hipotesis: return sejak awal jendela
bot (open 07:00 WIB = 00 UTC, atau open sesi London 14:00 WIB) sampai close candle keputusan J memprediksi arah sisa hari s.d. 23:00 WIB.
Uji MANDIRI (bukan gabungan) pra-registrasi 18 varian: mulai {00, 07 UTC} x keputusan close {12, 13, 14 UTC = 19/20/21 WIB} x SL {1, 2, tanpa
= tutup 23:00 saja tetapi r0 = 1 ATR} ATR; masuk open candle berikutnya, keluar 23:00 WIB (16 UTC open = close 15 UTC), urutan terburuk
(SL dicek dulu tiap candle), biaya 0,40 USD/r0, ambang |ret| >= 0 (tanpa penyetelan). Laporan R/trade & t per periode
2005-14 / 2015-17 / 2018-21 / 2022-26. Admisi ke bank malam: R/trade > 0 di KEEMPAT periode dan t(2018-21) >= 1,5.
Data Dukascopy saja (#120)."""
import os, sys, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path[:0] = [HERE, os.path.join(REPO, "riset", "massal")]
import xau as MX
D, A, F = MX.muat(None); T, O, H, L, C = D
hr = ((T // 3600) % 24).astype(int); day = (T // 86400).astype(int)
idx = {(int(d), int(h)): i for i, (d, h) in enumerate(zip(day, hr))}
PER = (("2005-14", 2005, 2015), ("2015-17", 2015, 2018), ("2018-21", 2018, 2022), ("2022-26", 2022, 2027))
def jalan(mulai, kep, sl):
    out = []
    for d in np.unique(day):
        i0 = idx.get((int(d), mulai)); ik = idx.get((int(d), kep)); ie = idx.get((int(d), 15))
        if i0 is None or ik is None or ie is None or ik + 1 > ie: continue
        a = A[ik]; 
        if not a > 0: continue
        arah = 1 if C[ik] > O[i0] else -1 if C[ik] < O[i0] else 0
        if arah == 0: continue
        e = O[ik + 1]; r0 = (sl or 1.0) * a; ex = C[ie]
        if sl:
            for j in range(ik + 1, ie + 1):
                if (arah == 1 and L[j] <= e - r0) or (arah == -1 and H[j] >= e + r0): ex = e - arah * r0; break
        out.append((time.gmtime(T[ik]).tm_year, (ex - e) * arah / r0 - 0.40 / r0))
    return out
print("varian | R/trade (t) per periode 2005-14 / 2015-17 / 2018-21 / 2022-26 | n/thn")
lolos = []
for mulai in (0, 7):
    for kep in (12, 13, 14):
        for sl in (1.0, 2.0, None):
            r = jalan(mulai, kep, sl); s = []
            for nm, a, b in PER:
                v = np.array([x for y, x in r if a <= y < b]); s.append((v.mean(), v.mean() / (v.std() / np.sqrt(len(v)))))
            ok = all(m_ > 0 for m_, _ in s) and s[2][1] >= 1.5
            if ok: lolos.append((mulai, kep, sl))
            print(f"mulai{mulai:02d} kep{kep} sl{sl}: " + " / ".join(f"{m_:+.3f} ({t:+.1f})" for m_, t in s) + f" | {len(r)/22:.0f}" + ("  <- ADMISI" if ok else ""))
print("admisi:", lolos)
