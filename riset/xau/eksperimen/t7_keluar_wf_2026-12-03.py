"""#107 WALK-FORWARD lapisan keluar T7 di atas LIVE v2 (sesi 3 Des 2026). Pra-registrasi (ditulis SEBELUM melihat hasil WF):
GRID (336 varian, termasuk juara tanpa lapisan):
  kunci (b, k): None | b 0,5 k {0,1 0,25} | b {0,75 1,0 1,5} k {0,1 0,25 0,5}
  parsial (p, f): None | p {0,75 1,0 1,5} x f {0,33 0,5}
  jeda beruntun: None | 4 | 6 | 8
SKOR PILIH (jendela pilih, semua tahun di jendela, risiko 0,8% = risiko B.8b): (-tahun minus, jumlah target T1,T3-T8 lolos,
  -kalah beruntun, rasio R/thn : DD R). Maksimum dipilih.
JENDELA (anchored): pilih <=2017 uji 2018-19 | <=2019 uji 2020-21 | <=2021 uji 2022-23 | <=2023 uji 2024-26.
Uji disambung 2018-2026 -> inti.nilai (risiko 0,5 & 0,8; T1 sejak 2015 = semua tahun uji), signifikansi.banding vs juara
(mulai 2018-01-01), stres -0,03 R/trade. Versi final = pilihan jendela terakhir (<=2023).
Pemakaian: python riset/xau/eksperimen/t7_keluar_wf_2026-12-03.py [data_dir]"""
import calendar, itertools, json, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path[:0] = [HERE, os.path.join(REPO, "riset", "massal"), os.path.join(REPO, "riset")]
import xau as B, inti, signifikansi as SG, t7_keluar_xau as TK

GRID = []
for (b, k), (p, f), jd in itertools.product(
        [(None, None), (0.5, 0.1), (0.5, 0.25)] + [(b, k) for b in (0.75, 1.0, 1.5) for k in (0.1, 0.25, 0.5)],
        [(None, 0.0)] + [(p, f) for p in (0.75, 1.0, 1.5) for f in (0.33, 0.5)], (None, 4, 6, 8)):
    GRID.append((b, k, p, f, jd))
JEN = ((2017, 2018, 2019), (2019, 2020, 2021), (2021, 2022, 2023), (2023, 2024, 2026))
R_PILIH = 0.8


def nama(g):
    b, k, p, f, jd = g
    return f"kunci{b}/{k} parsial{p}/{f} jeda{jd}"


def skor(tr, a1):
    s = inti.nilai(tr, R_PILIH, None, f"{a1 + 1}-01-01", B.MINGGU_MIN)
    if not s: return (-99,)
    return (-len(s["minus"]), int(s["n_lolos"]), -s["beruntun"], s["rasio"])


def potong(tr, y0, y1):
    return [x for x in tr if inti.ts(f"{y0}-01-01") <= x["t0"] < inti.ts(f"{y1 + 1}-01-01")]


def ringkas(s):
    return (f"n {s['n']} PF {s['pf']:.2f} WR {s['wr']*100:.0f}% {s['persen']:+.1f}%/thn DD {s['dd']:.1f}% ({s['ddR']:.1f}R) "
            f"runtun {s['beruntun']} {s['mgg']:.1f}/mg minus {s['minus']} lolos {s['n_lolos']}/7 {[k for k, v in s['lolos'].items() if not v]}")


if __name__ == "__main__":
    t = time.time()
    D, A, F = B.muat(sys.argv[1] if len(sys.argv) > 1 else None)
    L = TK.Lapis(D, A, F)
    V = {g: L.jalan(*g) for g in GRID}
    J = V[(None, None, None, 0.0, None)]
    print(f"{len(V)} varian ({time.time() - t:.0f} dtk)")
    uji, uj, pilih = [], [], []
    for a1, b0, b1 in JEN:
        best = max(V, key=lambda g: skor(V[g], a1)); pilih.append((a1, best))
        print(f"pilih <= {a1}: {nama(best)} skor {tuple(round(v, 3) for v in skor(V[best], a1))} | juara {tuple(round(v, 3) for v in skor(J, a1))}")
        uji += potong(V[best], b0, b1); uj += potong(J, b0, b1)
        for r in (0.5, 0.8):
            sp, sj = inti.nilai(potong(V[best], b0, b1), r), inti.nilai(potong(J, b0, b1), r)
            print(f"   uji {b0}-{b1} @{r}: penantang {ringkas(sp)}\n                   juara     {ringkas(sj)}")
    hasil = dict(pilih=[(a, nama(g)) for a, g in pilih])
    for r in (0.5, 0.8):
        sp, sj = inti.nilai(uji, r, t1_mulai=2015, minggu_min=B.MINGGU_MIN), inti.nilai(uj, r, t1_mulai=2015, minggu_min=B.MINGGU_MIN)
        print(f"WF disambung 2018-26 @{r}: penantang {ringkas(sp)}\n                          juara     {ringkas(sj)}")
        hasil[f"wf_{r}"] = dict(pen={k: sp[k] for k in ("n", "pf", "wr", "persen", "dd", "ddR", "beruntun", "mgg", "minus", "n_lolos")},
                                jua={k: sj[k] for k in ("n", "pf", "wr", "persen", "dd", "ddR", "beruntun", "mgg", "minus", "n_lolos")})
    t18 = calendar.timegm((2018, 1, 1, 0, 0, 0))
    g = SG.banding([(int(x["t1"]), x["r"]) for x in uj], [(int(x["t1"]), x["r"]) for x in uji], t18, None)
    gs = SG.banding([(int(x["t1"]), x["r"] - B.STRES) for x in uj], [(int(x["t1"]), x["r"] - B.STRES) for x in uji], t18, None)
    ss = inti.nilai([dict(x, r=x["r"] - B.STRES) for x in uji], 0.5, t1_mulai=2015)
    print(f"P_rasio {g['P_rasio_lebih_baik']} P_R {g['P_R_lebih_baik']} pen {g['penantang']} juara {g['juara']} | stres P_rasio {gs['P_rasio_lebih_baik']} PF stres {ss['pf']:.2f} minus {ss['minus']}")
    hasil.update(P_rasio=g["P_rasio_lebih_baik"], P_R=g["P_R_lebih_baik"], P_rasio_stres=gs["P_rasio_lebih_baik"], pf_stres=ss["pf"])
    fin = pilih[-1][1]
    print("\nVERSI FINAL (pilih <= 2023):", nama(fin))
    for r in (0.5, 0.8):
        for a in (None, "2015-01-01", "2022-01-01"):
            s = inti.nilai(V[fin], r, a, None, B.MINGGU_MIN, 2015); sj = inti.nilai(J, r, a, None, B.MINGGU_MIN, 2015)
            print(f"  @{r} sejak {a or 'awal'}: final {ringkas(s)}\n  {'':>22}juara {ringkas(sj)}")
    print("Tahun (% @0,5) final:", inti.nilai(V[fin], 0.5)["thn"])
    # 10 teratas data penuh (informasi saja; TIDAK dipakai memilih)
    top = sorted(V, key=lambda g: skor(V[g], 2026), reverse=True)[:10]
    print("\n10 teratas data PENUH (bias seleksi, hanya informasi):")
    for g_ in top: print(f"  {nama(g_):<40} {tuple(round(v, 3) for v in skor(V[g_], 2026))}")
    json.dump(hasil, open("/tmp/t7_keluar_wf_xau.json", "w"), indent=1, default=float)
