"""#114 SUMBER EDGE BARU 2018-21 dari bank ide CAPEX 4 Des (X022 FIX-USD-EMAS & X024 XAG LEAD-LAG). Sesi rutin 7 Des 2026.
PRA-REGISTRASI (ditulis SEBELUM melihat hasil apa pun; 14 varian, tidak ditambah setelah hasil):
Jam UTC (candle H1 dicap jam BUKA; bot tutup = close candle 15 UTC = 23:00 WIB). Musim panas Inggris (BST) = Minggu terakhir
Maret s.d. Minggu terakhir Oktober.
  FX   (X022a) fix FX WM/Reuters 16:00 London = 16 UTC (GMT) / 15 UTC (BST). SELL XAU di open candle (fix - L jam), keluar di
       fix (close candle fix-1). Mekanisme: dealer membeli USD menjelang fix -> emas (harga USD) tertekan [Krohn, Mueller & Whelan
       2024 J.Finance; Caminschi & Heaney 2014]. L {2, 3, 4} x SL {1,0 1,5} ATR = 6.
  PM   (X022b) BUY setelah fix emas LBMA PM 15:00 London (15 UTC GMT / 14 UTC BST): masuk open candle fix, keluar 23:00 WIB
       (close candle 15 UTC). Mekanisme: tekanan jual lindung nilai fix berbalik. SL {1,0 1,5} = 2.
  XAG  (X024) z = (rX - b*rS)/sd, rX/rS = ln(close 07 UTC / open 00 UTC) emas/perak hari itu; b & sd = regresi OLS 60 hari bursa
       s.d. KEMARIN (tanpa melihat masa depan). |z| >= k -> FADE emas ke arah perak (d = -sign z), market open candle 08 UTC
       (15:00 WIB, sesudah keputusan revenge), keluar 23:00 WIB. Perak hanya sinyal (Dukascopy BID 2015+). k {1,0 1,5 2,0} x SL
       {1,0 1,5} = 6.
Semua: SL x ATR14 H1 candle keputusan (lewati bila <= 0,5 USD), SL dicek dulu tiap candle termasuk candle masuk (terburuk),
biaya 0,40 USD/r0; STRES = biaya 0,60 USD/r0 + 0,03 R/trade. Hari Sabtu/Minggu dilewati.
ATURAN ADMISI (pra-registrasi): varian LAYAK dibawa ke WF gabung (#109b, posisi kedua seperti #111/#112) hanya bila bersih STRES
  > 0 di SETIAP periode yang tersedia (2005-14, 2015-17, 2018-21, 2022-26; XAG mulai 2015) DAN t >= 2 di 2005-2021 (XAG 2015-21)
  DAN tetangga (SL lain / L atau k bersebelahan) ikut positif di 2018-21. Bila tidak ada yang layak -> keluarga GAGAL, tidak ada WF.
Pemakaian: python edge_fix_xag_2026-12-07.py <dir_xag_bulanan> [out.json]"""
import glob, json, os, sys, time, datetime as dt
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path[:0] = [HERE, os.path.join(REPO, "riset", "massal"), os.path.join(REPO, "riset")]
import strat_mesin as sm

BIAYA, BIAYA_S, STRES = 0.40, 0.60, 0.03
VARIAN = ([("FX", L, s) for L in (2, 3, 4) for s in (1.0, 1.5)] + [("PM", 0, s) for s in (1.0, 1.5)]
          + [("XAG", k, s) for k in (1.0, 1.5, 2.0) for s in (1.0, 1.5)])


def bst(d):
    """True bila tanggal (UTC) dalam musim panas Inggris."""
    def minggu_akhir(y, mo):
        x = dt.date(y, mo, 31)
        return x - dt.timedelta(days=(x.weekday() + 1) % 7)
    return minggu_akhir(d.year, 3) <= d < minggu_akhir(d.year, 10)


def muat_xag(d):
    rows = []
    for f in sorted(glob.glob(os.path.join(d, "*.json"))): rows += json.load(open(f))
    rows = [r for r in rows if not (r[1] == r[2] == r[3] == r[4])]
    return {int(r[0]): r for r in rows}


class Modul:
    def __init__(s, D, A, xag=None):
        s.D, s.A = D, A; T = np.asarray(D[0]); s.T = T
        s.HR = ((T // 3600) % 24).astype(int); day = (T // 86400).astype(int); s.hari = {}
        for i, dd in enumerate(day): s.hari.setdefault(int(dd), {})[int(s.HR[i])] = i
        s.xag = xag or {}; s._z = None

    def _trade(s, q, k, d, sl, jam_keluar, strat):
        """Market di open candle k (keputusan dari candle q yang sudah close); keluar close candle jam_keluar (UTC) atau SL."""
        D, A, T = s.D, s.A, s.T; T_, O, H, L, C = D
        dist = sl * A[q]
        if dist <= 0.5 or k >= len(T) or int(T[k]) // 86400 != int(T[q]) // 86400 and q != k: return None
        e = O[k]; slp = e - d * dist; hari = int(T[k]) // 86400
        for j in range(k, min(k + 12, len(T))):
            if int(T[j]) // 86400 != hari: return None
            if (d == 1 and L[j] <= slp) or (d == -1 and H[j] >= slp):
                return dict(d=d, e=e, ex=slp, r0=dist, t0=T[k], t1=T[j], why="SL", w=1.0, ip=q, i0=k, R=-1.0, strat=strat)
            if s.HR[j] == jam_keluar:
                return dict(d=d, e=e, ex=C[j], r0=dist, t0=T[k], t1=T[j], why="TUTUP", w=1.0, ip=q, i0=k,
                            R=(C[j] - e) * d / dist, strat=strat)
        return None

    def zxag(s):
        """z harian (kunci hari UTC) dari regresi 60 hari bursa sampai kemarin."""
        if s._z is not None: return s._z
        D = s.D; O, C = D[1], D[4]; hist = []; z = {}
        for dd, h in sorted(s.hari.items()):
            if time.gmtime(dd * 86400).tm_wday >= 5 or 0 not in h or 7 not in h: continue
            t0, t7 = dd * 86400, dd * 86400 + 7 * 3600
            if t0 not in s.xag or t7 not in s.xag: continue
            rx = np.log(C[h[7]] / O[h[0]]); rs = np.log(s.xag[t7][4] / s.xag[t0][1])
            if len(hist) >= 60:
                X = np.array(hist[-60:]); b = np.polyfit(X[:, 1], X[:, 0], 1)
                res = X[:, 0] - np.polyval(b, X[:, 1]); sd = res.std(ddof=2)
                if sd > 0: z[dd] = (rx - np.polyval(b, rs)) / sd
            hist.append((rx, rs))
        s._z = z; return z

    def jalan(s, v):
        out = []
        for dd, h in sorted(s.hari.items()):
            if time.gmtime(dd * 86400).tm_wday >= 5: continue
            musim = bst(dt.date(1970, 1, 1) + dt.timedelta(days=dd))
            if v[0] == "FX":
                fix = 15 if musim else 16; j0 = fix - v[1]
                if j0 not in h or j0 - 1 not in h: continue
                x = s._trade(h[j0 - 1], h[j0], -1, v[2], fix - 1, "FIX")
            elif v[0] == "PM":
                fix = 14 if musim else 15
                if fix not in h or fix - 1 not in h: continue
                x = s._trade(h[fix - 1], h[fix], 1, v[2], 15, "PM")
            else:
                z = s.zxag().get(dd)
                if z is None or abs(z) < v[1] or 7 not in h or 8 not in h: continue
                x = s._trade(h[7], h[8], -1 if z > 0 else 1, v[2], 15, "XAG")
            if x: out.append(x)
        return out


def rb(x, stres=False):
    return (x["R"] - (BIAYA_S if stres else BIAYA) / x["r0"] - (STRES if stres else 0)) * x.get("w", 1.0)


if __name__ == "__main__":
    import xau as B, mesin_v2 as V2
    D, A, F = B.muat(None); M = Modul(D, A, muat_xag(sys.argv[1]))
    J = B.ke_inti(V2.trades(D, A, F)); jd = {}
    for x in J: jd[int(x["t1"]) // 86400] = jd.get(int(x["t1"]) // 86400, 0) + x["r"]
    PER = (("2005-14", 2005, 2014), ("2015-17", 2015, 2017), ("2018-21", 2018, 2021), ("2022-26", 2022, 2026))
    yr = lambda x: time.gmtime(int(x["t1"])).tm_year
    hasil = {}
    print("varian        " + "".join(f"{p:>24}" for p, _, _ in PER) + "   t05-21  stres per periode        2018/19/20/21   korel v2")
    for v in VARIAN:
        tr = M.jalan(v); nm = "-".join(str(a) for a in v); row = {}; rs = {}
        for p, a, b in PER:
            r = [rb(x) for x in tr if a <= yr(x) <= b]
            row[p] = (len(r), round(float(np.mean(r)), 3) if r else None, round(float(np.sum(r)), 1))
            rs[p] = round(float(np.mean([rb(x, True) for x in tr if a <= yr(x) <= b])), 3) if r else None
        r21 = np.array([rb(x) for x in tr if yr(x) <= 2021])
        t = float(r21.mean() / r21.std(ddof=1) * np.sqrt(len(r21))) if len(r21) > 2 else None
        th = {y: round(sum(rb(x) for x in tr if yr(x) == y), 1) for y in range(2005, 2027)}
        md = {}
        for x in tr: md[int(x["t1"]) // 86400] = md.get(int(x["t1"]) // 86400, 0) + rb(x)
        ks = [k for k in md if 2018 <= time.gmtime(k * 86400).tm_year <= 2021]
        kor = round(float(np.corrcoef([md[k] for k in ks], [jd.get(k, 0) for k in ks])[0, 1]), 3) if len(ks) > 20 else None
        layak = all(v_ is None or v_ > 0 for v_ in rs.values()) and t is not None and t >= 2
        print(f"{nm:<14}" + "".join(f"{n:>6} {m if m is not None else '-':>8} {s_:>+8}" for n, m, s_ in row.values())
              + f"   {str(None if t is None else round(t, 2)):>6}  {list(rs.values())}   {th[2018]:+.1f}/{th[2019]:+.1f}/{th[2020]:+.1f}/{th[2021]:+.1f}"
              f"   {kor}{'  LAYAK' if layak else ''}")
        hasil[nm] = dict(periode=row, stres=rs, t_2005_21=t, tahun=th, korelasi_v2_2018_21=kor, layak=layak)
    arg = [a for a in sys.argv[2:] if not a.startswith("--")]
    if arg: json.dump(hasil, open(arg[0], "w"), indent=1, default=float)
