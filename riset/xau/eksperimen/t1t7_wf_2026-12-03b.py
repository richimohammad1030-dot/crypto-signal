"""#109/#110 WALK-FORWARD lapisan T1/T7 di atas LIVE v2 + revenge (sesi 3 Des 2026 b). PRA-REGISTRASI (ditulis sebelum WF):
GRID (19 x 13 x 4 = 988 varian, termasuk juara tanpa lapisan) x risiko {0,5 0,65 0,8} (risiko dipilih juga, B.8b):
  monitor per strategi (hari, ambang, w): None | {180,270,365} x {0,9 1,0 1,1} x {0 0,5}
  kunci saat runtun (N, b, k): None | N {4,5,6,8} x (b,k) {(0,5 0,15) (0,75 0,15) (0,5 0,25)}
  bobot KOMBO wk: {1,0 1,25 1,5 2,0}
SKOR PILIH (data 2005 s.d. akhir jendela pilih, target milestone, T8 >= 3/mg): (-tahun minus 2015+, target T1,T3-T8 lolos,
  -tahun minus 2005-2014, -kalah beruntun, rasio R/thn : DD R). Maksimum dipilih (seri -> risiko terkecil / varian pertama).
JENDELA (anchored): pilih <=2017 uji 2018-19 | <=2019 uji 2020-21 | <=2021 uji 2022-23 | <=2023 uji 2024-Okt 2026.
Uji disambung 2018-2026: r x (risiko/0,5) dinilai @0,5 (= % ekuitas pada risiko terpilih); juara = v2+revenge @0,5 (live).
signifikansi.banding (P_rasio bebas skala, R mentah tanpa skala risiko) vs juara mulai 2018-01-01; stres -0,03 R/trade.
Versi final = pilihan jendela terakhir (<=2023) diukur 2005-26. Pemakaian: python riset/xau/eksperimen/t1t7_wf_2026-12-03b.py"""
import calendar, itertools, json, os, sys, time
import importlib.util as iu
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path[:0] = [HERE, os.path.join(REPO, "riset", "massal"), os.path.join(REPO, "riset")]
import xau as B, inti, signifikansi as SG
_s = iu.spec_from_file_location("lapis_t1t7", os.path.join(HERE, "lapis_t1t7_2026-12-03b.py")); LP = iu.module_from_spec(_s); _s.loader.exec_module(LP)

MON = [None] + [(h, a, w) for h in (180, 270, 365) for a in (0.9, 1.0, 1.1) for w in (0.0, 0.5)]
KUN = [None] + [(n, b, k) for n in (4, 5, 6, 8) for b, k in ((0.5, 0.15), (0.75, 0.15), (0.5, 0.25))]
WK = (1.0, 1.25, 1.5, 2.0)
RIS = (0.5, 0.65, 0.8)
GRID = list(itertools.product(MON, KUN, WK))
JEN = ((2017, 2018, 2019), (2019, 2020, 2021), (2021, 2022, 2023), (2023, 2024, 2026))
JUARA = (None, None, 1.0)


def jalan(E, g):
    mon, kun, wk = g
    return E.jalan(mon, *(kun if kun else (None, 0.5, 0.15)), wk=wk)


def nama(g, r=None):
    mon, kun, wk = g
    return (f"mon{mon or '-'} kunci_runtun{kun or '-'} kombo{wk}" + (f" @{r}" if r else ""))


def skor(tr, a1, r):
    s = inti.nilai(tr, r, "2005-01-01", f"{a1 + 1}-01-01", B.MINGGU_MIN, B.T1_MULAI)
    if not s: return (-99,)
    return (-len(s["minus"]), int(s["n_lolos"]), -len(s["minus_lama"]), -s["beruntun"], round(s["rasio"], 6))


def potong(tr, y0, y1):
    return [x for x in tr if inti.ts(f"{y0}-01-01") <= x["t0"] < inti.ts(f"{y1 + 1}-01-01")]


def skala(tr, r):
    return [dict(x, r=x["r"] * r / 0.5) for x in tr]


def ringkas(s):
    return (f"n {s['n']} PF {s['pf']:.2f} WR {s['wr']*100:.0f}% {s['persen']:+.1f}%/thn DD {s['dd']:.1f}% ({s['ddR']:.1f}R) "
            f"runtun {s['beruntun']} {s['mgg']:.1f}/mg minus {s['minus']} lama {s.get('minus_lama')} lolos {s['n_lolos']}/7 gagal {[k for k, v in s['lolos'].items() if not v]}")


def utama(out_json=None):
    t = time.time(); D, A, F = B.muat(None); E = LP.Eng(D, A, F)
    V = {g: jalan(E, g) for g in GRID}; J = V[JUARA]
    print(f"{len(V)} varian x {len(RIS)} risiko ({time.time() - t:.0f} dtk)")
    uji, uj, pilih, hasil = [], [], [], dict(jendela=[])
    for a1, b0, b1 in JEN:
        sk = {(g, r): skor(V[g], a1, r) for g in GRID for r in RIS}
        best = max(sk, key=lambda q: sk[q]); g, r = best; pilih.append(best)
        print(f"pilih <= {a1}: {nama(g, r)} skor {sk[best]} | juara@0,5 {sk[(JUARA, 0.5)]}")
        tu, tj = skala(potong(V[g], b0, b1), r), potong(J, b0, b1); uji += tu; uj += tj
        sp, sj = inti.nilai(tu, 0.5, minggu_min=B.MINGGU_MIN), inti.nilai(tj, 0.5, minggu_min=B.MINGGU_MIN)
        print(f"   uji {b0}-{b1}: penantang {ringkas(sp)}\n              juara     {ringkas(sj)}")
        hasil["jendela"].append(dict(pilih=a1, uji=f"{b0}-{b1}", varian=nama(g, r), pen_thn=sp["thn"], jua_thn=sj["thn"],
                                     pen_rthn=sp["rthn"], jua_rthn=sj["rthn"], pen_ddR=sp["ddR"], jua_ddR=sj["ddR"]))
    sp = inti.nilai(uji, 0.5, minggu_min=B.MINGGU_MIN, t1_mulai=B.T1_MULAI); sj = inti.nilai(uj, 0.5, minggu_min=B.MINGGU_MIN, t1_mulai=B.T1_MULAI)
    sj8 = inti.nilai(uj, 0.8, minggu_min=B.MINGGU_MIN, t1_mulai=B.T1_MULAI)
    print(f"WF disambung 2018-26 (risiko terpilih): penantang {ringkas(sp)}\n   tahun {sp['thn']}")
    print(f"                       juara @0,5 {ringkas(sj)}\n   tahun {sj['thn']}\n                       juara @0,8 {ringkas(sj8)}")
    t18 = calendar.timegm((2018, 1, 1, 0, 0, 0))
    mentah = []
    for (g, r), (a1, b0, b1) in zip(pilih, JEN): mentah += potong(V[g], b0, b1)
    G = SG.banding([(int(x["t1"]), x["r"]) for x in uj], [(int(x["t1"]), x["r"]) for x in mentah], t18, None)
    GS = SG.banding([(int(x["t1"]), x["r"] - B.STRES) for x in uj], [(int(x["t1"]), x["r"] - B.STRES) for x in mentah], t18, None)
    ss = inti.nilai([dict(x, r=x["r"] - B.STRES * (x["r"] and 1)) for x in uji], 0.5, t1_mulai=B.T1_MULAI, minggu_min=B.MINGGU_MIN)
    print(f"P_rasio {G['P_rasio_lebih_baik']} P_R {G['P_R_lebih_baik']} pen {G['penantang']} juara {G['juara']}\n"
          f"stres -0,03: P_rasio {GS['P_rasio_lebih_baik']} | WF stres {ringkas(ss)}")
    hasil.update(wf=ringkas(sp), wf_thn=sp["thn"], wf_lolos=sp["lolos"], juara=ringkas(sj), P_rasio=G["P_rasio_lebih_baik"],
                 P_R=G["P_R_lebih_baik"], P_rasio_stres=GS["P_rasio_lebih_baik"], wf_stres=ringkas(ss), wf_stres_lolos=ss["lolos"])
    g, r = pilih[-1]; fin = V[g]
    print(f"\nVERSI FINAL (pilih <= 2023): {nama(g, r)}")
    for a in ("2005-01-01", "2015-01-01", "2022-01-01"):
        s = inti.nilai(fin, r, a, None, B.MINGGU_MIN, B.T1_MULAI); s5 = inti.nilai(J, 0.5, a, None, B.MINGGU_MIN, B.T1_MULAI)
        print(f"  sejak {a}: final {ringkas(s)}\n  {'':>18}juara {ringkas(s5)}")
        hasil[f"final_{a[:4]}"] = dict(ringkas=ringkas(s), lolos=s["lolos"], thn=s["thn"])
    sst = inti.nilai([dict(x, r=x["r"] - B.STRES) for x in fin], r, "2005-01-01", None, B.MINGGU_MIN, B.T1_MULAI)
    print(f"  final stres -0,03 2005-26: {ringkas(sst)}")
    hasil["final"] = nama(g, r); hasil["final_stres"] = ringkas(sst)
    # tetangga versi final (stabilitas, informasi): satu parameter digeser
    print("\nTetangga final (data 2005-26, risiko sama):")
    for g2 in GRID:
        beda = sum(a != b for a, b in zip(g2, g))
        if beda == 1:
            s = inti.nilai(V[g2], r, "2005-01-01", None, B.MINGGU_MIN, B.T1_MULAI); print(f"  {nama(g2):<62} {ringkas(s)}")
    if out_json: json.dump(hasil, open(out_json, "w"), indent=1, default=float)
    return hasil


if __name__ == "__main__":
    utama(sys.argv[1] if len(sys.argv) > 1 else None)
