"""T7 XAU lewat MANAJEMEN KELUAR di atas LIVE v2 (ide #107, sesi 3 Des 2026). Sinyal/entry v2 TIDAK berubah.
Lapisan (meniru riset/massal/t7_overlay.py crypto, versi XAU H1 dengan revenge dihitung ULANG sesudah lapisan):
  KUNCI b/k  : setelah HIGH (BUY) / LOW (SELL) candle mencapai +b R, SL pindah ke +k R mulai candle BERIKUTNYA.
               Candle berikutnya open <= +k R -> keluar di open (bisa < -1R bila gap; tidak dibatasi = anti-optimis);
               low/high menyentuh +k R -> keluar di +k R. Di candle keluar asli (TP/TUTUP) kunci dianggap kena lebih dulu.
  PARSIAL p/f: f bagian ditutup limit di +p R di candle pertama yang menyentuh +p R; TIDAK dihitung di candle isi (urutan
               tidak diketahui), di candle SL asli, atau di candle keluar kunci (ambigu = terburuk, ATURAN G.1).
  Biaya tambahan 0,02 R tiap keluar baru (di luar 0,40 USD/r0 yang dikurangi ke_inti).
  REVENGE (ATURAN J) dihitung ULANG dari trade nyata SESUDAH lapisan: trade yang keluar oleh kunci bukan SL -> tidak ada revenge
  (sama seperti bot live). Trade revenge ikut dilapis. Jeda beruntun (inti.jeda_beruntun) opsional: revenge dari trade yang
  dilewati ikut hilang.
Pemakaian: L = Lapis(D, A, F); tr = L.jalan(b, k, p, f, jeda) -> trade format inti (r bersih x bobot)."""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "..", "..", "massal")]
import mesin_v2 as V2, audit_mesin as m, strat_mesin as sm

BIAYA_X = 0.02


class Lapis:
    def __init__(self, D, A, F, nyata=None):
        self.D, self.A, self.F = D, A, F
        self.T = np.asarray(D[0]); self.idx = {int(t): i for i, t in enumerate(self.T)}
        self.nyata = nyata if nyata is not None else V2.trades(D, A, F, rev=False)
        self._jl = {}

    def _jalur(self, x):
        key = (int(x["t0"]), int(x["t1"]), x["d"], round(float(x["e"]), 4))
        if key not in self._jl:
            T, O, H, L, C = self.D
            i0, i1 = self.idx[int(x["t0"])], self.idx[int(x["t1"])]
            s = slice(i0, i1 + 1); e, d, r0 = x["e"], x["d"], x["r0"]
            fav = (H[s] - e) / r0 if d == 1 else (e - L[s]) / r0
            adv = (L[s] - e) / r0 if d == 1 else (e - H[s]) / r0
            opn = (O[s] - e) * d / r0
            self._jl[key] = (fav, adv, opn, i0)
        return self._jl[key]

    def satu(self, x, b, k, p, f):
        """Kembalikan salinan trade (format mentah: R sebelum biaya, why, t1) sesudah lapisan."""
        if b is None and p is None: return dict(x)
        fav, adv, opn, i0 = self._jalur(x); n = len(fav); R0, why = x["R"], x["why"]
        j_out, r_rest = None, R0
        if b is not None:
            hit = np.flatnonzero(fav[1:] >= b)            # candle isi tidak dipakai memicu kunci
            if len(hit):
                j0 = hit[0] + 2
                for j in range(j0, n):
                    if opn[j] <= k: j_out, r_rest = j, opn[j] - BIAYA_X; break
                    if adv[j] <= k: j_out, r_rest = j, k - BIAYA_X; break
        R, sisa = r_rest, 1.0
        if p is not None and f > 0:
            batas = j_out if j_out is not None else n - 1   # candle terakhir yang boleh mengisi parsial (eksklusif bila ambigu)
            hit = np.flatnonzero(fav[1:] >= p) + 1
            ok = False
            if len(hit):
                j = hit[0]
                if j < batas: ok = True
                elif j == batas and j_out is None and why in ("TP", "TUTUP") and not (why == "TP" and p > R0): ok = True
            if ok: R = f * (p - BIAYA_X) + (1 - f) * r_rest
        y = dict(x, R=R)
        if j_out is not None:
            y["why"] = "KUNCI"; y["t1"] = self.T[i0 + j_out]
        return y

    def revenge(self, nyata):
        """Salinan V2.revenge + tautan induk (indeks dalam `nyata`)."""
        D, A = self.D, self.A; T, O, H, L, C = D
        HR = ((self.T // 3600) % 24).astype(int); kep = set(m.gb.SUS_JAM_UTC); out = []
        for ii, x in enumerate(nyata):
            if x.get("why") != "SL" or x["strat"] == "REV": continue
            j = self.idx[int(x["t1"])]
            if HR[j] == sm.CLOSE: continue
            q = j
            while q < len(T) and HR[q] not in kep and HR[q] != sm.CLOSE: q += 1
            if q >= len(T) - 1 or HR[q] not in kep or HR[q] > V2.REV_JAM_MAKS: continue
            dist = V2.REV_SL * A[q]
            if dist <= 0.5: continue
            d = -x["d"]; kq = q + 1; e = O[kq]
            ex, t1, why = sm._kelola(D, kq, d, e, e - d * dist, e + d * V2.REV_TP * dist)
            if why == "TUTUP" and (int(t1) // 3600) % 24 != sm.CLOSE: continue
            out.append(dict(d=d, e=e, ex=ex, r0=dist, t0=T[kq], t1=t1, why=why, w=x["w"], ip=q, i0=kq, R=(ex - e) * d / dist,
                            strat="REV", induk=ii))
        return out

    def jalan(self, b=None, k=0.1, p=None, f=0.0, jeda=None, rev_lapis=True, mentah=False):
        ny = [self.satu(x, b, k, p, f) for x in self.nyata]
        for i, x in enumerate(ny): x["_id"] = i
        rv = self.revenge(ny)
        if rev_lapis: rv = [dict(self.satu(x, b, k, p, f), induk=x["induk"]) for x in rv]
        semua = sorted(ny + rv, key=lambda x: x["t0"])
        tr = [dict(t0=x["t0"], t1=x["t1"], r=(x["R"] - V2.BIAYA / x["r0"]) * x["w"], w=x["w"], strat=x["strat"], ip=x.get("ip"),
                   _id=x.get("_id"), induk=x.get("induk")) for x in semua if x["w"] > 0]
        if jeda: tr = jeda_induk(tr, jeda)
        tr.sort(key=lambda x: x["t1"])
        return (tr, semua) if mentah else tr


def jeda_induk(trades, k):
    """inti.jeda_beruntun + revenge dari trade yang dilewati ikut dilewati (di bot live tidak akan muncul)."""
    semua = sorted(trades, key=lambda x: x["t0"]); tutup = sorted(semua, key=lambda x: x["t1"])
    out, ambil, ambil_id, j, runtun, jeda = [], set(), set(), 0, 0, False
    for x in semua:
        while j < len(tutup) and tutup[j]["t1"] < x["t0"]:
            y = tutup[j]; j += 1
            if id(y) in ambil:
                runtun = runtun + 1 if y["r"] < 0 else 0
                if runtun >= k: jeda = True
            elif jeda and y["r"] > 0:
                jeda, runtun = False, 0
        if x.get("induk") is not None and x["induk"] not in ambil_id: continue
        if not jeda:
            ambil.add(id(x)); out.append(x)
            if x.get("_id") is not None: ambil_id.add(x["_id"])
    return out
