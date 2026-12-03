"""Mesin lapisan T1/T7 di atas LIVE v2 + revenge (sesi 3 Des 2026 b, ide #109/#110). Sinyal/entry v2 TIDAK berubah.
Lapisan (semua tanpa melihat masa depan; status dihitung dari trade yang SUDAH tutup, t1 < t0):
  MONITOR EDGE PER STRATEGI (T2/T1, #110): bobot trade strategi S x w bila PF trade BAYANGAN S (v2 tanpa lapisan, sudah tutup)
      dalam `hari` terakhir < ambang (min 20 trade). REV ikut faktor induknya (w=0 -> induk & revenge hilang, ATURAN J).
  BOBOT KOMBO wk (#110): bobot trade KOMBO x wk (KOMBO = penyumbang positif 2018/2021).
  KUNCI SAAT RUNTUN (T7, #109): bila bot sedang kalah beruntun >= N (trade nyata, sesudah lapisan) maka trade BERIKUTNYA memakai
      kunci b/k (t7_keluar_xau.Lapis.satu: setelah +b R, SL pindah ke +k R mulai candle berikutnya; candle isi tidak memicu;
      gap open tanpa batas; +0,02 R biaya keluar). Hanya aktif saat runtun -> pemenang besar keluar 22:00 tetap utuh.
  REVENGE dihitung ULANG dari trade nyata sesudah lapisan (kunci != SL -> tanpa revenge), sama dengan mesin_v2.revenge.
  k_bersih (#109b): k dihitung BERSIH setelah biaya (level kunci = k + 0,40 USD/r0 + 0,02 R) agar kunci tidak jadi ~0R di r0 kecil.
Tanpa lapisan = juara IDENTIK (6.193 trade 2004-Okt 2026). Pemakaian: E = Eng(D, A, F); tr = E.jalan(mon, kunci_n, b, k, wk)."""
import bisect, heapq, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "..", "..", "massal")]
import mesin_v2 as V2, audit_mesin as m, strat_mesin as sm, t7_keluar_xau as TK


class Eng:
    def __init__(s, D, A, F):
        s.L = TK.Lapis(D, A, F); s.D, s.A = D, A
        s.HR = ((s.L.T // 3600) % 24).astype(int); s.kep = set(m.gb.SUS_JAM_UTC)
        base = s.L.jalan()
        s.shc = {}
        for k in {x["strat"] for x in base}:
            g = sorted([x for x in base if x["strat"] == k], key=lambda x: x["t1"])
            s.shc[k] = ([x["t1"] for x in g], np.cumsum([max(x["r"], 0) for x in g]), np.cumsum([max(-x["r"], 0) for x in g]))

    def pf(s, strat, t0, hari, nmin=20):
        t1, pos, neg = s.shc[strat]; j = bisect.bisect_left(t1, t0); i = bisect.bisect_left(t1, t0 - hari * 86400)
        if j - i < nmin: return None
        p = pos[j - 1] - (pos[i - 1] if i else 0); q = neg[j - 1] - (neg[i - 1] if i else 0)
        return p / q if q > 0 else 99.0

    def revenge1(s, x):
        """mesin_v2.revenge untuk satu trade nyata (salinan logika, jam dicache)."""
        D, A, T, HR = s.D, s.A, s.L.T, s.HR; O = D[1]
        j = s.L.idx[int(x["t1"])]
        if HR[j] == sm.CLOSE: return None
        q = j
        while q < len(T) and HR[q] not in s.kep and HR[q] != sm.CLOSE: q += 1
        if q >= len(T) - 1 or HR[q] not in s.kep or HR[q] > V2.REV_JAM_MAKS: return None
        dist = V2.REV_SL * A[q]
        if dist <= 0.5: return None
        d = -x["d"]; kq = q + 1; e = O[kq]
        ex, t1, why = sm._kelola(D, kq, d, e, e - d * dist, e + d * V2.REV_TP * dist)
        if why == "TUTUP" and (int(t1) // 3600) % 24 != sm.CLOSE: return None
        return dict(d=d, e=e, ex=ex, r0=dist, t0=T[kq], t1=t1, why=why, w=x["w"], ip=q, i0=kq, R=(ex - e) * d / dist, strat="REV")

    def jalan(s, mon=None, kunci_n=None, b=0.5, k=0.15, wk=1.0, k_bersih=False):
        """k_bersih=True (#109b): k = untung BERSIH; level kunci = k + biaya 0,40 USD/r0 + 0,02 R (tahan biaya kecil di r0 kecil)."""
        L = s.L; ev = []; c = 0
        for x in L.nyata: ev.append((x["t0"], c, x, None)); c += 1
        heapq.heapify(ev); tutup = []; runtun = 0; out = []
        while ev:
            t0, _, x, fpar = heapq.heappop(ev)
            while tutup and tutup[0][0] < t0:
                _, _, r = heapq.heappop(tutup); runtun = runtun + 1 if r < 0 else 0
            if fpar is not None: f = fpar
            else:
                f = 1.0
                if mon:
                    hari, amb, wt = mon; p = s.pf(x["strat"], t0, hari)
                    if p is not None and p < amb: f = wt
                if x["strat"] == "KOMBO": f *= wk
            if f <= 0 or x["w"] <= 0: continue
            kk = k + V2.BIAYA / x["r0"] + TK.BIAYA_X if k_bersih else k
            y = L.satu(x, b, kk, None, 0.0) if (kunci_n is not None and runtun >= kunci_n) else dict(x)
            r = (y["R"] - V2.BIAYA / y["r0"]) * y["w"] * f
            out.append(dict(t0=y["t0"], t1=y["t1"], r=r, w=y["w"] * f, strat=y["strat"], why=y["why"], kunci=y is not x and kunci_n is not None and runtun >= kunci_n))
            heapq.heappush(tutup, (y["t1"], c, r)); c += 1
            if y["why"] == "SL" and y["strat"] != "REV":
                z = s.revenge1(y)
                if z is not None: heapq.heappush(ev, (z["t0"], c, z, f)); c += 1
        return sorted(out, key=lambda x: x["t1"])
