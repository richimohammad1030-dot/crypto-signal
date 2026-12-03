"""FX MILESTONE 3 Des 2026 (c) putaran 2 — SUMBER EDGE BARU: modul MOS (momentum sesi London/NY dari open 07:00 WIB) di slot
bot SUSULAN. Struktur 3 bot tetap (UTAMA 07:00 / SUSULAN / LANJUT), tutup 23:00 WIB.

=== PRA-REGISTRASI (ditulis SETELAH putaran 1 edge_tenang_fx_2026-12-03c.py, SEBELUM skrip ini dijalankan) ===
Asal ide & KONTAMINASI (jujur): "momentum sesi London/NY" sudah ada di daftar hipotesis direktur SEBELUM sesi ini. Putaran 1
(fade TENANG, kebalikan persis) GAGAL di SEMUA 12 tahun (PF 0,63-0,74, mis. V<0,9: tiap tahun minus kecuali 2022) → harga yang
sudah menjauh ≥ m·ATR dari open 07:00 WIB pada 15:00-22:00 WIB cenderung MELANJUTKAN, bukan kembali. Karena kebalikan itu dilihat
di data penuh (termasuk 2019/2023), hipotesis putaran 2 TERKONTAMINASI SEBAGIAN; seleksi tetap WF berjangkar dan dilaporkan apa
adanya. Catatan: "momentum London" (jam London, STRATEGI.md) pernah gagal — definisi beda (jam tunggal, tanpa jangkar open 07:00).
Mekanisme: aliran order institusional London/NY (fixing, rebalancing) berlanjut intraday; harga yang sudah menembus jangkar
pembukaan hari dengan jarak berarti cenderung trending sampai tutup NY (Elaut, Frömmel & Lampaert 2018: intraday momentum FX).

Aturan MOS: Selasa-Jumat, pair-hari TANPA isi UTAMA (syarat SUSULAN). J = open 07:00 WIB. BUY STOP di J + m·ATR14 D1, SELL STOP
di J − m·ATR (OCO), aktif 15:00-22:00 WIB; sisi yang levelnya sudah tersentuh 07:00-15:00 WIB tidak dipasang (tidak masuk di
harga yang sudah lewat). Isi = harga MELEWATI level 0,5 pip; gap → isi di open. SL s·ATR di belakang entry, TP t × R; tutup 23:00.
Candle isi: SL tersentuh di candle isi → −1R (terburuk), TP tidak dihitung di candle isi. Candle berikut: SL & TP sama-sama
tersentuh → SL. Spread asli pair dikurangkan.
Penempatan: "isi" = hanya pair-hari yang SUSULAN tidak punya order (SUSULAN utuh) · "gantiV" = isi + pada pair-hari tenang (ATR14/ATR100 <
V) slot SUSULAN memakai MOS (SUSULAN breakout tidak dipasang) · "gantisemua" = SUSULAN didefinisikan ulang = MOS di semua pair-hari.
GRID TERDAFTAR: MOS {tanpa} ∪ (m {0,25, 0,4} × s {0,25, 0,4} × t {1,0, 1,5} × penempatan {isi, ganti0,9, ganti1,0, gantisemua})
  = 33 × H3 {tanpa, C0,10 W0,5, C0,10 W0} × lapisan {O0..O3} (sama dengan putaran 1) = 396 varian.
SKOR, WF berjangkar, P_rasio, stres: sama dengan putaran 1. Kepekaan: --tanpa-stres. Validasi M5: --m5 (pilihan terakhir, 4 pair).
Catatan: parameter jalur="mesin" ditambahkan SETELAH putaran 2 dijalankan (dipakai putaran 3, sesi_mom_jalur_fx); default
"terburuk" = aturan yang dipakai di hasil putaran 2.
Jalankan: python riset/fx/eksperimen/sesi_mom_fx_2026-12-03c.py"""
import os, sys, time, itertools, calendar
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np
import t7_keluar_fx as T
import backtest as B
from backtest import atr, prev_daily
import fx_live as FL, inti
E1 = __import__("edge_tenang_fx_2026-12-03c")

STRES, JENDELA, skor, ring, per_modul = E1.STRES, E1.JENDELA, E1.skor, E1.ring, E1.per_modul
T_ON, T_OFF, T_END, EPS_PIP = E1.T_ON, E1.T_OFF, E1.T_END, E1.EPS_PIP


def mos_semua(data, filled, sus_days, m, s, t, jalur="terburuk"):
    out = []
    for P in data:
        idx, D = prev_daily(P); A = atr(D); A100 = atr(D, 100); eps = EPS_PIP * P.pip
        for d, j in idx.items():
            dow = (d + 3) % 7
            if j < 110 or dow == 0 or dow >= 5 or (P.name, d) in filled: continue
            a = A[j]
            if not (a > 0 and A100[j] > 0): continue
            sl_ = P.day_slice(d)
            if sl_ is None: continue
            s0, e0 = sl_; tt = P.t[s0:e0]
            if tt[0] != d * 86400: continue
            anc = P.o[s0]; k_on = np.searchsorted(tt, d * 86400 + T_ON * 3600)
            if k_on == 0 or k_on >= len(tt): continue
            hi_pre, lo_pre = P.h[s0:s0 + k_on].max(), P.l[s0:s0 + k_on].min()
            Lu, Ld = anc + m * a, anc - m * a; legs = []
            if hi_pre < Lu: legs.append(1)
            if lo_pre > Ld: legs.append(-1)
            if not legs: continue
            r0 = s * a; side = None
            for i in range(s0 + k_on, e0):
                if P.t[i] >= d * 86400 + T_OFF * 3600: break
                fu = 1 in legs and P.h[i] >= Lu + eps; fd = -1 in legs and P.l[i] <= Ld - eps
                if fu or fd:
                    side = 1 if fu else -1; i_f = i; break
            if side is None: continue
            L = Lu if side > 0 else Ld
            fill = P.o[i_f] if (side > 0 and P.o[i_f] > L) or (side < 0 and P.o[i_f] < L) else L
            SL = fill - side * r0; TP = fill + side * t * r0; ex = None; t_ex = int(P.t[i_f])
            if jalur == "terburuk":
                if (side > 0 and P.l[i_f] <= SL) or (side < 0 and P.h[i_f] >= SL) or (fu and fd): ex = SL
            else:   # putaran 3: jalur OHLC mesin (naik O-L-H-C, turun O-H-L-C): SL di candle isi hanya bila tersentuh SETELAH isi
                naik = P.c[i_f] >= P.o[i_f]
                if fu and fd: ex = SL
                elif side > 0 and ((not naik and P.l[i_f] <= SL) or (naik and P.c[i_f] <= SL)): ex = SL
                elif side < 0 and ((naik and P.h[i_f] >= SL) or (not naik and P.c[i_f] >= SL)): ex = SL
            i = i_f + 1
            while ex is None and i < e0:
                ti = P.t[i]; t_ex = int(ti)
                if ti >= d * 86400 + T_END * 3600: ex = P.o[i]; break
                o_, h_, l_ = P.o[i], P.h[i], P.l[i]
                if side > 0:
                    if o_ <= SL or o_ >= TP: ex = o_; break
                    if l_ <= SL: ex = SL; break
                    if h_ >= TP: ex = TP; break
                else:
                    if o_ >= SL or o_ <= TP: ex = o_; break
                    if h_ >= SL: ex = SL; break
                    if l_ <= TP: ex = TP; break
                i += 1
            if ex is None: ex = P.c[e0 - 1]; t_ex = int(P.t[e0 - 1])
            r = side * (ex - fill) / r0 - P.spread / r0
            out.append(dict(t0=int(P.t[i_f]), t1=max(t_ex, int(P.t[i_f])) + 1, r=float(r), w=1.0, strat="MOS", pair=P.name,
                            vol=float(a / A100[j]), has_sus=(P.name, d) in sus_days, hari=d, e=float(fill), d=side, r0=float(r0),
                            sp=float(P.spread / r0)))
    return sorted(out, key=lambda x: x["t1"])


GRID_MOS = [None] + list(itertools.product((0.25, 0.4), (0.25, 0.4), (1.0, 1.5), ("isi", "ganti0.9", "ganti1.0", "gantisemua")))
GRID_H3, GRID_O = E1.GRID_H3, E1.GRID_O


class Ruang2(E1.Ruang):
    JALUR = "terburuk"

    def mos(self, m, s, t):
        k = ("mos", m, s, t, self.JALUR)
        if k not in self._ten: self._ten[k] = mos_semua(self.data, self.filled, self.sus_days, m, s, t, self.JALUR)
        return self._ten[k]

    def varian2(self, mos, h3, o):
        tr = self.lap[o]
        if o in ("O2", "O3"): tr = [x for x in tr if x["strat"] != "SUS" or (x["pair"], x["t0"], x["strat"]) in self.keep]
        if h3:
            c, w = h3; tr = [dict(x, r=x["r"] * w, w=w) if x.get("sp", 0) > c else x for x in tr]; tr = [x for x in tr if x["w"] > 0]
        if mos:
            m, s, t, pen = mos; cal = self.mos(m, s, t)
            if pen == "isi": cal = [x for x in cal if not x["has_sus"]]
            else:
                V = 99.0 if pen == "gantisemua" else float(pen[5:])
                hari = self.tenang_vol(V) if V < 99 else None
                cal = [x for x in cal if x["vol"] < V or not x["has_sus"]] if V < 99 else cal
                tr = [x for x in tr if not (x["strat"] == "SUS" and (hari is None or (x["pair"], x["t0"] // 86400) in hari))]
            tr = sorted(tr + cal, key=lambda x: x["t1"])
        if o == "O1": tr = inti.monitor_pf(tr, 365, 1.0, 0.5, 20, "pair")
        if o == "O2": tr = inti.monitor_pf(tr, 365, 1.0, 0.0, 20, "pair")
        if o == "O3": tr = inti.monitor_pf(tr, 365, 1.0, 0.5, 20, "pair")
        return tr


def nama(mos, h3, o):
    t = "MOS-" if not mos else f"MOS m{mos[0]} s{mos[1]} t{mos[2]} {mos[3]}"
    return f"{t} | H3 {h3 or '-'} | {o}"


def wf(RU, V, base, ST, lab=""):
    import signifikansi as SG
    SK = {n: [skor(RU.varian2(*k), 2015, a1, ST) for a1, _, _ in JENDELA] for n, k in V.items()}
    print(f"\n== walk-forward berjangkar {lab} ==")
    uji, uj, pilih = [], [], []
    for w, (a1, b0, b1) in enumerate(JENDELA):
        best = max(V, key=lambda n: SK[n][w]); pilih.append(best); tr = RU.varian2(*V[best])
        print(f"pilih 2015-{a1}: {best} skor {SK[best][w]} | juara {skor(base, 2015, a1, ST)}")
        print("   uji", ring(best, tr, f"{b0}-01-01", f"{b1 + 1}-01-01"))
        uji += [x for x in tr if b0 <= inti.tahun(x["t0"]) <= b1]; uj += [x for x in base if b0 <= inti.tahun(x["t0"]) <= b1]
    print("STITCH uji 2019-2026:"); print(ring("WF penantang", uji)); print(ring("juara", uj))
    print(ring("WF penantang stres", uji, None, None, STRES)); print(ring("juara stres", uj, None, None, STRES))
    print("per modul (R/thn) WF:", per_modul(uji))
    t19 = calendar.timegm((2019, 1, 1, 0, 0, 0)); t23 = calendar.timegm((2023, 1, 1, 0, 0, 0)); P = {}
    for nm, mul, s in (("2019+", t19, 0.0), ("2019+ stres", t19, STRES), ("2023+", t23, 0.0), ("2023+ stres", t23, STRES)):
        g = SG.banding([(x["t1"], x["r"] - s) for x in uj], [(x["t1"], x["r"] - s) for x in uji], mul, None); P[nm] = g["P_rasio_lebih_baik"]
        print(f"P_rasio {nm}: {g['P_rasio_lebih_baik']} P_R {g['P_R_lebih_baik']} pen {g['penantang']} jr {g['juara']}")
    return SK, pilih, uji, P


if __name__ == "__main__":
    import fx as BANK
    t_ = time.time(); TS = "--tanpa-stres" in sys.argv
    data = BANK.muat(None)[0]; RU = Ruang2(data); base = RU.base
    V = {nama(*k): k for k in itertools.product(GRID_MOS, GRID_H3, GRID_O)}; print(len(V), "varian terdaftar", flush=True)
    print("\n== MOS mandiri (semua calon tanpa saringan; info) ==")
    for m, s, t in itertools.product((0.25, 0.4), (0.25, 0.4), (1.0, 1.5)):
        print(ring(f"MOS m{m} s{s} t{t}", RU.mos(m, s, t), "2015-06-01")); print(ring("   stres", RU.mos(m, s, t), "2015-06-01", None, STRES))
    SK, pilih, uji, P = wf(RU, V, base, 0.0 if TS else STRES, "(KEPEKAAN tanpa stres)" if TS else "(skor stres terdaftar)")
    print("\n== 10 teratas data penuh (info, BUKAN pilihan) ==")
    for n in sorted(V, key=lambda n: skor(RU.varian2(*V[n]), 2015, 2026, STRES), reverse=True)[:10]:
        print(ring(n, RU.varian2(*V[n]), "2015-06-01"))
    akhir = pilih[-1]; tr = RU.varian2(*V[akhir]); print("\nPILIHAN TERAKHIR (<=2024) di data penuh:", akhir)
    print(ring("semua", tr, "2015-06-01")); print(ring("OOS 2023+", tr, "2023-01-01"))
    print(ring("semua stres", tr, "2015-06-01", None, STRES)); print("per modul:", per_modul(tr))
    mos, h3, o = V[akhir]
    if mos:
        print("\n== tetangga pilihan terakhir (data penuh) ==")
        for i, opts in enumerate(((0.25, 0.4), (0.25, 0.4), (1.0, 1.5))):
            for v in opts:
                if v == mos[i]: continue
                m2 = list(mos); m2[i] = v; m2 = tuple(m2); tr2 = RU.varian2(m2, h3, o)
                print(ring(nama(m2, h3, o), tr2, "2015-06-01")); print(ring("   stres", tr2, "2015-06-01", None, STRES))
    print(f"selesai {time.time() - t_:.0f} dtk")
