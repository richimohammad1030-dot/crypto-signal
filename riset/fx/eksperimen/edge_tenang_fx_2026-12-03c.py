"""FX MILESTONE 3 Des 2026 (c) — SUMBER EDGE BARU untuk T1 (2019/2023) di dalam struktur 3 bot: modul TENANG (fade intraday
rezim volatilitas rendah) di slot bot SUSULAN + saklar rezim BIAYA ex-ante. Pustaka juga dipakai F018 ACAK malam.

=== PRA-REGISTRASI (ditulis SEBELUM skrip ini dijalankan sekali pun; grid tidak diubah setelah melihat hasil) ===
Latar (sudah diketahui sebelum sesi ini, dari log 3 Des b): tahun minus WF = 2019 & 2023; SUSULAN (breakout ulang level minggu
lalu) = modul rugi 2019; 2019 = volatilitas rendah, spread/R tertinggi. Lapisan/saringan/monitor dari data lama gagal WF.
Konsekuensi: perlu sumber edge yang TIDAK bergantung pada breakout dan secara mekanisme diuntungkan rezim tenang.

H1 (modul TENANG, slot SUSULAN, karakter berbeda = mean reversion): pada hari tenang, harga FX intraday cenderung berputar di
   sekitar harga pembukaan / pusat range kemarin (likuiditas penyedia pasar, tanpa kejutan berita besar); breakout (UTAMA/SUSULAN)
   justru paling sering palsu di rezim itu. Alasan dari mekanisme, BUKAN dari angka 2019/2023 (angka per tahun modul ini belum
   pernah dilihat). Literatur: Osler 2003 (klaster order take-profit/stop di level → pantulan intraday), Lo & MacKinlay-type
   reversal intraday di rezim volatilitas rendah. CATATAN JUJUR: "PENGISI fade Asia / balik ke tengah range" (STRATEGI.md, gagal)
   bertetangga dengan ide ini; bedanya di sini = syarat rezim tenang ex-ante + slot SUSULAN (bukan semua hari tanpa entry).
   Aturan: Selasa-Jumat, pair-hari TANPA isi UTAMA (sama dengan syarat SUSULAN), rezim vol = ATR14/ATR100 D1 (hari yang sudah
   close) < V. Jangkar J = open 07:00 WIB ("open") atau tengah range D1 kemarin ("mid"). Limit SELL di J + m·ATR, limit BUY di
   J − m·ATR (OCO), aktif 15:00-22:00 WIB (sama dengan jam SUSULAN, keputusan setelah UTAMA kadaluarsa 14:00); sisi yang levelnya
   SUDAH tersentuh 07:00-15:00 WIB tidak dipasang. SL s·ATR di luar level; TP = jangkar ("J") atau 1R ("1R"); tutup 23:00 WIB.
   Isi limit hanya bila harga MELEWATI level 0,5 pip (G.3). Candle isi: bila SL tersentuh di candle isi → −1R; TP TIDAK dihitung
   di candle isi (G.1). Candle berikutnya: SL & TP sama-sama tersentuh → SL. Gap melewati SL/TP → keluar di open. Spread asli
   pair (Exness + 0,2 pip, sama dengan mesin) dikurangkan dari tiap trade.
   Penempatan: "isi" = hanya pair-hari tenang yang SUSULAN tidak punya order (kedua level minggu lalu sudah tertembus — dapat
   dihitung saat keputusan, tanpa lihat masa depan) → SUSULAN tetap utuh; "ganti" = SAKLAR REZIM: pada pair-hari tenang slot
   SUSULAN memakai TENANG, breakout ulang SUSULAN tidak dipasang.
H3 (saklar BIAYA ex-ante per trade): spread / jarak SL (dalam R, diketahui sebelum order) > C → risiko × W untuk UTAMA, SUSULAN,
   LANJUT. C = 0,10 TETAP (angka bulat dari mekanisme: edge kotor breakout ±0,1-0,2R/trade per STRATEGI.md → biaya > 0,10R
   memakan sebagian besar edge), bukan kuantil yang dipas. TERKONTAMINASI SEBAGIAN: diagnosa 3 Des b sudah melihat bahwa
   spread/R 2019 tertinggi → dilaporkan sebagai kepekaan, bukan bukti.
LAPISAN (dari #27, sudah diuji): O0 tanpa · O1 monitor PF pair 365h<1 → 0,5× · O2 kunci 1,0→0,4 + 50% @1,5R + rng5 SUS + monitor
   pair w0 (pilihan WF-2 koreksi) · O3 kunci 0,75→0,4 + 50% @1,5R + rng5 SUS + monitor pair w0,5. Monitor dihitung SETELAH modul
   TENANG ditambahkan (TENANG ikut dimonitor per pair) → O1-O3 = monitor edge T2.

GRID TERDAFTAR: TENANG {tanpa} ∪ (jangkar {open, mid} × m {0,25, 0,4} × s {0,25, 0,4} × TP {J, 1R} × V {0,8, 0,9, 1,0, semua}
   × penempatan {isi, ganti}) = 1 + 128;  × H3 {tanpa, C0,10 W0,5, C0,10 W0} = 3;  × lapisan {O0..O3} = 4  → 1.548 varian.
SELEKSI WF berjangkar (sama dengan sesi 3 Des b): pilih 2015..a1 / uji: ≤2018→2019-20, ≤2020→2021-22, ≤2022→2023-24,
   ≤2024→2025-26. SKOR (r − 0,05R stres, jendela pilih): (−tahun minus, target lolos T1,T3-T8 dengan T8 ≥ 3/mgg, −runtun, rasio).
   Uji gabungan per target (normal & stres), P_rasio (signifikansi.banding) vs juara live 2019+ dan 2023+ (normal & stres).
   Kepekaan (BUKAN pilihan): skor tanpa stres. Validasi M5 (4 pair 2020-26) untuk pilihan terakhir bila memakai TENANG.
Jalankan: python riset/fx/eksperimen/edge_tenang_fx_2026-12-03c.py [--m5]"""
import os, sys, time, itertools, calendar
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np
import t7_keluar_fx as T
import backtest as B
from backtest import atr, prev_daily
import fx_live as FL, inti

STRES = 0.05
JENDELA = ((2018, 2019, 2020), (2020, 2021, 2022), (2022, 2023, 2024), (2024, 2025, 2026))
EPS_PIP = 0.5
T_ON, T_OFF, T_END = 8, 15, 16          # jam UTC: 15:00, 22:00, 23:00 WIB


def tenang_semua(data, filled, sus_days, jangkar, m, s, tp):
    """Semua calon trade TENANG (pair-hari Selasa-Jumat tanpa isi UTAMA) + fitur vol & has_sus untuk disaring kemudian."""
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
            s0, e0 = sl_
            t = P.t[s0:e0]
            if t[0] != d * 86400: continue
            anc = P.o[s0] if jangkar == "open" else 0.5 * (D["h"][j] + D["l"][j])
            k_on = np.searchsorted(t, d * 86400 + T_ON * 3600)
            if k_on == 0 or k_on >= len(t): continue
            hi_pre, lo_pre = P.h[s0:s0 + k_on].max(), P.l[s0:s0 + k_on].min()
            Ls, Lb = anc + m * a, anc - m * a
            legs = []
            if hi_pre < Ls: legs.append(-1)
            if lo_pre > Lb: legs.append(1)
            if not legs: continue
            r0 = s * a; side = None
            for i in range(s0 + k_on, e0):
                if P.t[i] >= d * 86400 + T_OFF * 3600: break
                fs = -1 in legs and P.h[i] >= Ls + eps; fb = 1 in legs and P.l[i] <= Lb - eps
                if fs or fb:
                    side = -1 if fs else 1; i_f = i; break       # dua sisi di candle sama: ambil sell (konservatif: SL dicek di bawah)
            if side is None: continue
            L = Ls if side < 0 else Lb
            SL = L - side * r0; TP = (anc if tp == "J" else L + side * r0)
            ex = None; t_ex = int(P.t[i_f])
            # candle isi: SL tersentuh → -1R (TP diabaikan)
            if (side < 0 and P.h[i_f] >= SL) or (side > 0 and P.l[i_f] <= SL): ex = SL
            if fs and fb: ex = SL                                   # ambigu dua sisi → anggap terburuk
            i = i_f + 1
            while ex is None and i < e0:
                ti = P.t[i]
                if ti >= d * 86400 + T_END * 3600: ex = P.o[i]; t_ex = int(ti); break
                o_, h_, l_ = P.o[i], P.h[i], P.l[i]; t_ex = int(ti)
                if side < 0:
                    if o_ >= SL or o_ <= TP: ex = o_; break
                    if h_ >= SL: ex = SL; break
                    if l_ <= TP: ex = TP; break
                else:
                    if o_ <= SL or o_ >= TP: ex = o_; break
                    if l_ <= SL: ex = SL; break
                    if h_ >= TP: ex = TP; break
                i += 1
            if ex is None: ex = P.c[e0 - 1]; t_ex = int(P.t[e0 - 1])
            r = side * (ex - L) / r0 - P.spread / r0
            out.append(dict(t0=int(P.t[i_f]), t1=max(t_ex, int(P.t[i_f])) + 1, r=float(r), w=1.0,
                            strat="TEN", pair=P.name, vol=float(a / A100[j]), has_sus=(P.name, d) in sus_days, hari=d))
    return sorted(out, key=lambda x: x["t1"])


def sus_order_days(data):
    """(pair, hari) di mana bot SUSULAN memasang order (diketahui saat keputusan 15:00 WIB)."""
    import riset_putaran6 as P6, riset_putaran7 as P7
    UK, SK = dict(FL.UK), dict(FL.SK)
    B.MAX_DAY = 2
    try: main = B.portfolio(P6.run_gen(data, P6.utama_gen(UK)))
    finally: B.MAX_DAY = 4
    filled = {(t["pair"], t["t"] // 86400) for t in main}
    g = P7.sus_gen(dict(SK, um=UK["dow"]), filled, UK["exp"]); days = set()
    for P in data:
        for d, lst in g(P).items():
            if lst: days.add((P.name, d))
    return filled, days


GRID_TEN = [None] + list(itertools.product(("open", "mid"), (0.25, 0.4), (0.25, 0.4), ("J", "1R"), (0.8, 0.9, 1.0, 99.0), ("isi", "ganti")))
GRID_H3 = [None, (0.10, 0.5), (0.10, 0.0)]
GRID_O = ["O0", "O1", "O2", "O3"]


class Ruang:
    """Menyiapkan bahan (base, lapisan, calon TENANG) sekali; varian(...) merakit satu varian."""
    def __init__(self, data, M=None):
        import fx as BANK, keluarga_usulan as KU
        M = M or BANK.Mesin(data); KU._C.clear()
        self.base = T.mentah(data); jal = T.pembuat_jalur(data); FE = KU._fitur(M)
        self.keep = {(x["pair"], x["t0"], x["strat"]) for x in KU._wf(self.base, FE, ("SUS",), "rng5", 0.8, 0.0, "atas", None)}
        self.lap = {"O0": self.base, "O1": self.base, "O2": T.lapis(self.base, jal, 1.0, 0.4, 1.5, 0.5),
                    "O3": T.lapis(self.base, jal, 0.75, 0.4, 1.5, 0.5)}
        self.filled, self.sus_days = sus_order_days(data); self.data = data; self._ten = {}

    def ten(self, jangkar, m, s, tp):
        k = (jangkar, m, s, tp)
        if k not in self._ten: self._ten[k] = tenang_semua(self.data, self.filled, self.sus_days, jangkar, m, s, tp)
        return self._ten[k]

    def varian(self, ten, h3, o):
        tr = self.lap[o]
        if o in ("O2", "O3"): tr = [x for x in tr if x["strat"] != "SUS" or (x["pair"], x["t0"], x["strat"]) in self.keep]
        if h3:
            c, w = h3; tr = [dict(x, r=x["r"] * w, w=w) if x.get("sp", 0) > c else x for x in tr]; tr = [x for x in tr if x["w"] > 0]
        if ten:
            jangkar, m, s, tp, V, pen = ten
            cal = [x for x in self.ten(jangkar, m, s, tp) if x["vol"] < V and (pen == "ganti" or not x["has_sus"])]
            if pen == "ganti":
                # saklar rezim: SUSULAN tidak dipasang pada pair-hari tenang (vol < V) — dihitung dari fitur hari, bukan dari isi TENANG
                tenang_hari = self.tenang_vol(V)
                tr = [x for x in tr if not (x["strat"] == "SUS" and (x["pair"], x["t0"] // 86400) in tenang_hari)]
            tr = sorted(tr + cal, key=lambda x: x["t1"])
        if o == "O1": tr = inti.monitor_pf(tr, 365, 1.0, 0.5, 20, "pair")
        if o == "O2": tr = inti.monitor_pf(tr, 365, 1.0, 0.0, 20, "pair")
        if o == "O3": tr = inti.monitor_pf(tr, 365, 1.0, 0.5, 20, "pair")
        return tr

    def tenang_vol(self, V):
        k = ("vol", V)
        if k not in self._ten:
            s = set()
            for P in self.data:
                idx, D = prev_daily(P); A = atr(D); A100 = atr(D, 100)
                for d, j in idx.items():
                    if j >= 110 and A100[j] > 0 and A[j] / A100[j] < V: s.add((P.name, d))
            self._ten[k] = s
        return self._ten[k]


def nama(ten, h3, o):
    t = "TEN-" if not ten else f"TEN {ten[0]} m{ten[1]} s{ten[2]} tp{ten[3]} V{ten[4]} {ten[5]}"
    return f"{t} | H3 {h3 or '-'} | {o}"


def skor(tr, y0, y1, stres=STRES):
    s = inti.nilai([dict(x, r=x["r"] - stres) for x in tr], FL.RISK_PCT, f"{y0}-01-01", f"{y1 + 1}-01-01", 3.0)
    if s is None: return (-99, 0, -99, 0)
    return (-len(s["minus"]), s["n_lolos"], -s["beruntun"], round(s["rasio"], 4))


def ring(nm, tr, a=None, b=None, stres=0.0):
    s = inti.nilai([dict(x, r=x["r"] - stres) for x in tr], FL.RISK_PCT, a, b, 3.0)
    if s is None: return f"{nm}: <10 trade"
    return (f"{nm:<62} n{s['n']} WR {s['wr']*100:.0f}% PF {s['pf']:.2f} %/thn {s['persen']:+.1f} DD {s['dd']:.1f}% runtun {s['beruntun']} "
            f"mgg {s['mgg']:.2f} minus {s['minus']} lolos {s['n_lolos']}/7 thn {s['thn']}")


def per_modul(tr):
    th = {}
    for x in tr: th.setdefault(x["strat"], {}).setdefault(inti.tahun(x["t1"]), 0.0); th[x["strat"]][inti.tahun(x["t1"])] += x["r"]
    return {k: {y: round(v, 1) for y, v in sorted(d.items())} for k, d in th.items()}


if __name__ == "__main__":
    import fx as BANK, signifikansi as SG
    t_ = time.time(); TANPA_STRES = "--tanpa-stres" in sys.argv
    data = BANK.muat(None)[0]; RU = Ruang(data)
    print("bahan siap", f"{time.time() - t_:.0f} dtk", flush=True)
    V = {}
    for ten, h3, o in itertools.product(GRID_TEN, GRID_H3, GRID_O):
        V[nama(ten, h3, o)] = (ten, h3, o)
    print(len(V), "varian terdaftar", flush=True)
    base = RU.base; ST = 0.0 if TANPA_STRES else STRES
    print("\n== juara (live) =="); print(ring("juara semua", base, "2015-06-01")); print(ring("juara stres", base, "2015-06-01", None, STRES))
    # skor semua varian per jendela (sekali rakit)
    SK = {}
    for i, (n, key) in enumerate(V.items()):
        tr = RU.varian(*key)
        SK[n] = [skor(tr, 2015, a1, ST) for a1, _, _ in JENDELA] + [skor(tr, 2015, 2026, ST)]
        if i % 200 == 0: print(i, f"{time.time() - t_:.0f} dtk", flush=True)
    print("\n== TENANG mandiri (semua calon, tanpa saringan; info) ==")
    for k in [("open", 0.25, 0.25, "J"), ("open", 0.4, 0.4, "J"), ("mid", 0.25, 0.25, "J"), ("mid", 0.4, 0.4, "1R")]:
        c = RU.ten(*k)
        for Vv in (0.8, 0.9, 99.0):
            print(ring(f"TEN {k} V<{Vv}", [x for x in c if x["vol"] < Vv], "2015-06-01"))
    print("\n== 10 teratas data penuh (skor; info, BUKAN pilihan) ==")
    for n in sorted(V, key=lambda n: SK[n][-1], reverse=True)[:10]: print(n, SK[n][-1])
    print("\n== walk-forward berjangkar ==" + (" (KEPEKAAN tanpa stres)" if TANPA_STRES else ""))
    uji, uj, pilih = [], [], []
    for w, (a1, b0, b1) in enumerate(JENDELA):
        best = max(V, key=lambda n: SK[n][w]); pilih.append(best); tr = RU.varian(*V[best])
        print(f"pilih 2015-{a1}: {best} skor {SK[best][w]} | juara {skor(base, 2015, a1, ST)}")
        print("   uji", ring(best, tr, f"{b0}-01-01", f"{b1 + 1}-01-01"))
        print("   jr ", ring("juara", base, f"{b0}-01-01", f"{b1 + 1}-01-01"))
        uji += [x for x in tr if b0 <= inti.tahun(x["t0"]) <= b1]; uj += [x for x in base if b0 <= inti.tahun(x["t0"]) <= b1]
    print("\nSTITCH uji 2019-2026:"); print(ring("WF penantang", uji)); print(ring("juara", uj))
    print(ring("WF penantang stres", uji, None, None, STRES)); print(ring("juara stres", uj, None, None, STRES))
    print("per modul (R/thn) WF:", per_modul(uji))
    t19 = calendar.timegm((2019, 1, 1, 0, 0, 0)); t23 = calendar.timegm((2023, 1, 1, 0, 0, 0))
    for nm, mul, s in (("2019+", t19, 0.0), ("2019+ stres", t19, STRES), ("2023+", t23, 0.0), ("2023+ stres", t23, STRES)):
        g = SG.banding([(x["t1"], x["r"] - s) for x in uj], [(x["t1"], x["r"] - s) for x in uji], mul, None)
        print(f"P_rasio {nm}: {g['P_rasio_lebih_baik']} P_R {g['P_R_lebih_baik']} pen {g['penantang']} jr {g['juara']}")
    akhir = pilih[-1]; tr = RU.varian(*V[akhir]); print("\nPILIHAN TERAKHIR (<=2024) di data penuh:", akhir)
    print(ring("semua", tr, "2015-06-01")); print(ring("OOS 2023+", tr, "2023-01-01"))
    print(ring("semua stres", tr, "2015-06-01", None, STRES)); print("per modul:", per_modul(tr))
    # tetangga pilihan terakhir (G.5): ubah satu parameter TENANG
    ten, h3, o = V[akhir]
    if ten:
        print("\n== tetangga pilihan terakhir (data penuh, stres) ==")
        for i, opts in enumerate(((0.25, 0.4), (0.25, 0.4), ("J", "1R"), (0.8, 0.9, 1.0, 99.0))):
            for v in opts:
                if v == ten[i + 1]: continue
                t2 = list(ten); t2[i + 1] = v; t2 = tuple(t2)
                print(ring(nama(t2, h3, o), RU.varian(t2, h3, o), "2015-06-01", None, STRES))
    print(f"selesai {time.time() - t_:.0f} dtk")
