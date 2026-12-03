"""#111 WALK-FORWARD sumber edge baru (modul posisi kedua LDN/NY/USD, edge_baru_2026-12-03c.py) di atas LIVE v2 + revenge,
digabung dengan kunci saat runtun #109b (T7) dan pilihan risiko (T5, B2). PRA-REGISTRASI (ditulis sebelum hasil bagian 1 maupun WF):
GRID (49 modul x 3 kunci = 147 varian) x risiko {0,5 0,65 0,8}:
  modul : None | 24 varian edge_baru (LDN 8, NY 8, USD 8) x bobot modul {0,5 1,0}
  kunci : None | #109b (N4, b0,5, k bersih 0,1) | (N4, b0,75, k bersih 0,2)   (= pilihan WF3 sesi 3 Des b)
  Aturan gabung: modul = posisi kedua (maks 2 posisi/hari, revenge v2 didahulukan), trade modul ikut runtun & kunci.
SKOR PILIH (2005 s.d. akhir jendela pilih; T1 dihitung 2015+, T8 >= 3/mg; target-dulu sesuai arahan milestone):
  (-tahun minus 2015+, target T1,T3-T8 lolos, -kalah beruntun, rasio R/thn : DD R). Seri -> risiko terkecil / varian pertama.
JENDELA anchored: pilih <=2017 uji 2018-19 | <=2019 uji 2020-21 | <=2021 uji 2022-23 | <=2023 uji 2024-Okt 2026.
Uji disambung 2018-26 dinilai @0,5 dengan r x (risiko/0,5) (= % ekuitas pada risiko terpilih). Juara = v2+revenge @0,5 (live).
signifikansi.banding (R mentah tanpa skala risiko) vs juara mulai 2018-01-01 -> P_rasio; stres -0,03 R/trade (P & WF stres).
Versi final = pilihan jendela terakhir (<=2023) diukur 2015-26 dan 2005-26 (informasi). Tetangga final dicetak (stabilitas).
Opsi --bagian2 (pra-registrasi kedua, ditulis setelah bagian 1 mandiri gagal, SEBELUM WF dijalankan): grid modul = bagian 1 (24)
  + bagian 2 (TREN 4, PDR 4) x bobot {0,5 1,0} -> 65 modul x 3 kunci = 195 varian; skor/jendela/penilaian sama.
  Catatan jujur: bagian 2 mandiri SUDAH dilihat (PDR ikut positif di 4 periode) sebelum WF ini; WF tetap memilih hanya dari data lalu.
Opsi --bagian3 (ditulis setelah WF --bagian2 [P_rasio 0,81, T1 gagal 2018/19/21 karena jendela <=2017/<=2019 belum memilih PDR],
  SEBELUM menjalankannya; TERKONTAMINASI: keluarga PDR dipilih setelah melihat hasil mandiri 2018-26 -> INFORMASI, bukan bukti
  milestone): modul None | PDR ikut jam 07 UTC x SL {0,75 1,0 1,5} x buf {0 0,25} x bobot {0,5 0,75 1,0} (18) x kunci
  {None, (3,0,5,0,2), (4,0,5,0,1), (4,0,75,0,2)} = 76 varian x risiko {0,5 0,65 0,8}.
Pemakaian: python riset/xau/eksperimen/edge_baru_wf_2026-12-03c.py [--bagian2|--bagian3] [out.json]"""
import calendar, heapq, itertools, json, os, sys, time
import importlib.util as iu
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path[:0] = [HERE, os.path.join(REPO, "riset", "massal"), os.path.join(REPO, "riset")]
import xau as B, inti, signifikansi as SG, mesin_v2 as V2, t7_keluar_xau as TK


def _imp(nm, f):
    s = iu.spec_from_file_location(nm, os.path.join(HERE, f)); x = iu.module_from_spec(s); s.loader.exec_module(x); return x


LP = _imp("lapis_t1t7", "lapis_t1t7_2026-12-03b.py")
EB = _imp("edge_baru", "edge_baru_2026-12-03c.py")

MODUL = [None] + [(v, w) for v in EB.VARIAN for w in (0.5, 1.0)]
KUN = [None, (4, 0.5, 0.1), (4, 0.75, 0.2)]
RIS = (0.5, 0.65, 0.8)
GRID = list(itertools.product(MODUL, KUN))
JEN = ((2017, 2018, 2019), (2019, 2020, 2021), (2021, 2022, 2023), (2023, 2024, 2026))
JUARA = (None, None)
MAKS_HARI = 2


def jalan_gabung(E, ekstra, kun, wm=1.0):
    """Lapis_t1t7.Eng.jalan (kunci #109b k bersih) + trade modul sebagai posisi kedua. Tanpa modul & kunci = juara identik."""
    L = E.L; ev = []; c = 0
    for x in L.nyata: ev.append((x["t0"], 0, c, x, None)); c += 1
    for x in ekstra or []: ev.append((x["t0"], 1, c, dict(x, w=wm), None)); c += 1
    heapq.heapify(ev); tutup = []; runtun = 0; out = []; nhari = {}
    while ev:
        t0, pr, _, x, fpar = heapq.heappop(ev)
        while tutup and tutup[0][0] < t0:
            _, _, r = heapq.heappop(tutup); runtun = runtun + 1 if r < 0 else 0
        dd = int(t0) // 86400
        if pr == 1 and nhari.get(dd, 0) >= MAKS_HARI: continue
        f = fpar if fpar is not None else 1.0
        if f <= 0 or x["w"] <= 0: continue
        nhari[dd] = nhari.get(dd, 0) + 1
        aktif = kun is not None and runtun >= kun[0]
        y = L.satu(x, kun[1], kun[2] + V2.BIAYA / x["r0"] + TK.BIAYA_X, None, 0.0) if aktif else dict(x)
        r = (y["R"] - V2.BIAYA / y["r0"]) * y["w"] * f
        out.append(dict(t0=y["t0"], t1=y["t1"], r=r, w=y["w"] * f, strat=y["strat"], why=y["why"], kunci=aktif))
        heapq.heappush(tutup, (y["t1"], c, r)); c += 1
        if y["why"] == "SL" and y["strat"] != "REV":
            z = E.revenge1(y)
            if z is not None: heapq.heappush(ev, (z["t0"], 0, c, z, f)); c += 1
    return sorted(out, key=lambda x: x["t1"])


def nama(g, r=None):
    mo, kun = g
    return (f"modul {EB.nama(mo[0]) + ' w' + str(mo[1]) if mo else '-'} kunci {kun or '-'}" + (f" @{r}" if r else ""))


def skor(tr, a1, r):
    s = inti.nilai(tr, r, "2005-01-01", f"{a1 + 1}-01-01", B.MINGGU_MIN, B.T1_MULAI)
    if not s: return (-99,)
    return (-len(s["minus"]), int(s["n_lolos"]), -s["beruntun"], round(s["rasio"], 6))


def potong(tr, y0, y1):
    return [x for x in tr if inti.ts(f"{y0}-01-01") <= x["t0"] < inti.ts(f"{y1 + 1}-01-01")]


def skala(tr, r):
    return [dict(x, r=x["r"] * r / 0.5) for x in tr]


def ringkas(s):
    return (f"n {s['n']} PF {s['pf']:.2f} WR {s['wr']*100:.0f}% {s['persen']:+.1f}%/thn DD {s['dd']:.1f}% ({s['ddR']:.1f}R) "
            f"runtun {s['beruntun']} {s['mgg']:.1f}/mg minus {s['minus']} lama {s.get('minus_lama')} lolos {s['n_lolos']}/7 "
            f"gagal {[k for k, v in s['lolos'].items() if not v]}")


def semua(D, A, F):
    E = LP.Eng(D, A, F); M = EB.Modul(D, A)
    mod = {v: M.jalan(v) for v in {g[0][0] for g in GRID if g[0]}}
    return E, {g: jalan_gabung(E, mod[g[0][0]] if g[0] else None, g[1], g[0][1] if g[0] else 1.0) for g in GRID}


def utama(out_json=None):
    t = time.time(); D, A, F = B.muat(None); E, V = semua(D, A, F); J = V[JUARA]
    cek = B.ke_inti(V2.trades(D, A, F))
    print(f"{len(V)} varian x {len(RIS)} risiko ({time.time() - t:.0f} dtk); juara identik: n {len(J)} vs {len(cek)}, "
          f"selisih {sum(x['r'] for x in J) - sum(x['r'] for x in cek):+.3f}R")
    uji, uj, pilih, hasil = [], [], [], dict(jendela=[])
    for a1, b0, b1 in JEN:
        sk = {(g, r): skor(V[g], a1, r) for g in GRID for r in RIS}
        best = max(sk, key=lambda q: sk[q]); g, r = best; pilih.append(best)
        top = sorted(sk, key=lambda q: sk[q], reverse=True)[:5]
        print(f"pilih <= {a1}: {nama(g, r)} skor {sk[best]} | juara@0,5 {sk[(JUARA, 0.5)]}")
        for q in top[1:]: print(f"      runner-up {nama(*q)} {sk[q]}")
        tu, tj = skala(potong(V[g], b0, b1), r), potong(J, b0, b1); uji += tu; uj += tj
        sp, sj = inti.nilai(tu, 0.5, minggu_min=B.MINGGU_MIN), inti.nilai(tj, 0.5, minggu_min=B.MINGGU_MIN)
        print(f"   uji {b0}-{b1}: penantang {ringkas(sp)}\n              juara     {ringkas(sj)}\n   thn pen {sp['thn']} | juara {sj['thn']}")
        hasil["jendela"].append(dict(pilih=a1, uji=f"{b0}-{b1}", varian=nama(g, r), pen_thn=sp["thn"], jua_thn=sj["thn"],
                                     pen=ringkas(sp), jua=ringkas(sj)))
    sp = inti.nilai(uji, 0.5, minggu_min=B.MINGGU_MIN, t1_mulai=B.T1_MULAI); sj = inti.nilai(uj, 0.5, minggu_min=B.MINGGU_MIN, t1_mulai=B.T1_MULAI)
    print(f"\nWF disambung 2018-26 (risiko terpilih): penantang {ringkas(sp)}\n   tahun {sp['thn']}")
    print(f"                       juara @0,5 {ringkas(sj)}\n   tahun {sj['thn']}")
    t18 = calendar.timegm((2018, 1, 1, 0, 0, 0)); mentah = []
    for (g, r), (a1, b0, b1) in zip(pilih, JEN): mentah += potong(V[g], b0, b1)
    G = SG.banding([(int(x["t1"]), x["r"]) for x in uj], [(int(x["t1"]), x["r"]) for x in mentah], t18, None)
    GS = SG.banding([(int(x["t1"]), x["r"] - B.STRES) for x in uj], [(int(x["t1"]), x["r"] - B.STRES) for x in mentah], t18, None)
    ss =inti.nilai([dict(x, r=x["r"] - B.STRES) for x in uji], 0.5, t1_mulai=B.T1_MULAI, minggu_min=B.MINGGU_MIN)
    print(f"P_rasio {G['P_rasio_lebih_baik']} P_R {G['P_R_lebih_baik']} pen {G['penantang']} juara {G['juara']}\n"
          f"stres -0,03: P_rasio {GS['P_rasio_lebih_baik']} | WF stres {ringkas(ss)}\n   tahun stres {ss['thn']}")
    hasil.update(wf=ringkas(sp), wf_thn=sp["thn"], wf_lolos=sp["lolos"], juara=ringkas(sj), P_rasio=G["P_rasio_lebih_baik"],
                 P_R=G["P_R_lebih_baik"], P_rasio_stres=GS["P_rasio_lebih_baik"], wf_stres=ringkas(ss), wf_stres_lolos=ss["lolos"],
                 wf_stres_thn=ss["thn"], pilihan=[nama(g, r) for g, r in pilih])
    g, r = pilih[-1]; fin = V[g]
    print(f"\nVERSI FINAL (pilih <= 2023): {nama(g, r)}")
    for a in ("2005-01-01", "2015-01-01"):
        s = inti.nilai(fin, r, a, None, B.MINGGU_MIN, B.T1_MULAI); s5 = inti.nilai(J, 0.5, a, None, B.MINGGU_MIN, B.T1_MULAI)
        print(f"  sejak {a}: final {ringkas(s)}\n     thn {s['thn']}\n  {'':>18}juara {ringkas(s5)}")
        hasil[f"final_{a[:4]}"] = dict(ringkas=ringkas(s), lolos=s["lolos"], thn=s["thn"])
    sst = inti.nilai([dict(x, r=x["r"] - B.STRES) for x in fin], r, "2015-01-01", None, B.MINGGU_MIN, B.T1_MULAI)
    print(f"  final stres -0,03 2015-26: {ringkas(sst)}")
    hasil["final"] = nama(g, r); hasil["final_stres_2015"] = ringkas(sst)
    print("\nTetangga final (2015-26, risiko sama):")
    for g2 in GRID:
        mo2, k2 = g2; mo, k = g
        if g2 == g: continue
        dekat = (k2 == k and mo2 and mo and (mo2[0][:2] == mo[0][:2])) or (mo2 == mo)
        if dekat:
            s = inti.nilai(V[g2], r, "2015-01-01", None, B.MINGGU_MIN, B.T1_MULAI); print(f"  {nama(g2):<56} {ringkas(s)}")
    if out_json: json.dump(hasil, open(out_json, "w"), indent=1, default=float)
    return hasil


if __name__ == "__main__":
    if "--bagian2" in sys.argv:
        MODUL = [None] + [(v, w) for v in EB.VARIAN + EB.VARIAN2 for w in (0.5, 1.0)]
        GRID = list(itertools.product(MODUL, KUN))
    if "--bagian3" in sys.argv:
        MODUL = [None] + [(("PDR", "ikut", sl, None, 7, bf), w) for sl in (0.75, 1.0, 1.5) for bf in (0.0, 0.25) for w in (0.5, 0.75, 1.0)]
        KUN = [None, (3, 0.5, 0.2), (4, 0.5, 0.1), (4, 0.75, 0.2)]
        GRID = list(itertools.product(MODUL, KUN))
    arg = [a for a in sys.argv[1:] if not a.startswith("--")]
    utama(arg[0] if arg else None)
