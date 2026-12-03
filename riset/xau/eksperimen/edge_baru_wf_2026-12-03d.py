"""#112 WALK-FORWARD modul kedua + rezim MR/K6 + PDR sederhana di atas LIVE v2 + revenge + kunci #109b. PRA-REGISTRASI
(ditulis SEBELUM menjalankan bagian 1 mandiri edge_baru_2026-12-03d.py maupun WF ini; tidak ada parameter yang disetel pada 2019/2021).
GRID UTAMA (18 modul x 4 rezim x 3 kunci = 216 varian) x risiko {0,5 0,65 0,8}:
  modul : None | PDR w{0,5 1,0} | PWR/VCE/ID/GAP/DON w{0,5 1,0} | PASANGAN PDR w0,5 + (PWR|VCE|ID|GAP|DON) w0,5
          (modul = posisi kedua: maks 2 posisi/hari, revenge v2 didahulukan, trade modul ikut runtun & kunci; sama dengan #111)
  rezim (arah b, aturan ex-ante "kekuatan tren menentukan MR vs tembusan"): v2 sudah mengecilkan MR (ER20 > q60) dan K6 (ER20 > q80)
          ke 0,5x. Varian: faktor tambahan untuk trade yang SUDAH dikecilkan rezim v2 (w_rez < 1): (MR, K6) in {(1,1) (0,1) (1,0) (0,0)}
          -> 0 = strategi itu dimatikan di rezim tren kuat (MR = lawan tren; K6 pada ER ekstrem = tembusan terlambat).
          Revenge dari trade yang dimatikan ikut hilang (ATURAN J tetap: revenge melekat pada trade nyata).
  kunci : None | (4, 0,5, 0,1) | (4, 0,75, 0,2)  (#109b, k bersih).
SKOR PILIH (2005 s.d. akhir jendela pilih; T1 2015+, T8 >= 3/mg): (-tahun minus 2015+, target T1,T3-T8 lolos, -runtun, rasio).
  Seri -> urutan grid (None/kecil dulu) & risiko terkecil.
JENDELA anchored: <=2017 uji 2018-19 | <=2019 uji 2020-21 | <=2021 uji 2022-23 | <=2023 uji 2024-Okt 2026.
Penilaian: uji disambung 2018-26 @risiko terpilih, per target; signifikansi.banding (R mentah) vs juara v2+revenge @0,5 sejak 2018
  -> P_rasio; stres -0,03 R/trade (P & WF stres); versi final (<=2023) 2015-26 + stres; tetangga final.
MODE --admisi (arah c, PDR/modul SEDERHANA tanpa pilih bobot; aturan ditulis sebelum hasil, tetapi TERKONTAMINASI sebagian: sudah
  diketahui PDR mandiri positif 2005-17): tiap jendela, modul (PDR + 5 baru, default tetap) DITERIMA bila mandiri bersih 2005..akhir
  jendela pilih rata-rata > 0 DAN t >= 2,0 (n >= 100). Semua modul diterima masuk dengan w 0,5 (urutan PDR, PWR, VCE, ID, GAP, DON);
  lalu rezim x kunci x risiko dipilih dengan skor yang sama (modul tidak boleh dibuang oleh skor -> diversifikasi struktural).
Pemakaian: python riset/xau/eksperimen/edge_baru_wf_2026-12-03d.py [--admisi] [out.json]"""
import calendar, heapq, itertools, json, os, sys, time
import importlib.util as iu
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path[:0] = [HERE, os.path.join(REPO, "riset", "massal"), os.path.join(REPO, "riset")]
import xau as B, inti, signifikansi as SG, mesin_v2 as V2, t7_keluar_xau as TK


def _imp(nm, f):
    s = iu.spec_from_file_location(nm, os.path.join(HERE, f)); x = iu.module_from_spec(s); s.loader.exec_module(x); return x


LP = _imp("lapis_t1t7", "lapis_t1t7_2026-12-03b.py")
WC = _imp("edge_wf_c", "edge_baru_wf_2026-12-03c.py")
E2 = _imp("edge_baru_d", "edge_baru_2026-12-03d.py")
skor, potong, skala, ringkas = WC.skor, WC.potong, WC.skala, WC.ringkas

MODUL = ([None, ((E2.PDR, 0.5),), ((E2.PDR, 1.0),)] + [((v, w),) for v in E2.BARU for w in (0.5, 1.0)]
         + [((E2.PDR, 0.5), (v, 0.5)) for v in E2.BARU])
REZ = [(1, 1), (0, 1), (1, 0), (0, 0)]
KUN = [None, (4, 0.5, 0.1), (4, 0.75, 0.2)]
RIS = (0.5, 0.65, 0.8)
JEN = ((2017, 2018, 2019), (2019, 2020, 2021), (2021, 2022, 2023), (2023, 2024, 2026))
JUARA = (None, (1, 1), None)
MAKS_HARI = 2


def gabung(E, ekstra, rez, kun):
    """WC.jalan_gabung + faktor rezim + beberapa modul (bobot per modul). Tanpa modul/rezim/kunci = juara identik."""
    L = E.L; ev = []; c = 0
    for x in L.nyata: ev.append((x["t0"], 0, c, x, None)); c += 1
    for pr, (tr, w) in enumerate(ekstra or [], 1):
        for x in tr: ev.append((x["t0"], pr, c, dict(x, w=w), None)); c += 1
    heapq.heapify(ev); tutup = []; runtun = 0; out = []; nhari = {}
    while ev:
        t0, pr, _, x, fpar = heapq.heappop(ev)
        while tutup and tutup[0][0] < t0:
            _, _, r = heapq.heappop(tutup); runtun = runtun + 1 if r < 0 else 0
        dd = int(t0) // 86400
        if pr >= 1 and nhari.get(dd, 0) >= MAKS_HARI: continue
        if fpar is not None: f = fpar
        else:
            f = 1.0
            if x.get("w_rez", 1.0) < 1.0:
                if x["strat"] == "MR": f = rez[0]
                elif x["strat"] == "K6": f = rez[1]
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
    mo, rez, kun = g
    m_ = "+".join(f"{E2.nama(v)} w{w}" for v, w in mo) if mo else "-"
    return f"modul {m_} rezim {rez} kunci {kun or '-'}" + (f" @{r}" if r else "")


def lolos_str(s):
    return " ".join(f"{k}{'✓' if v else '✗'}" for k, v in s["lolos"].items())


def utama(admisi=False, out_json=None):
    t = time.time(); D, A, F = B.muat(None); E = LP.Eng(D, A, F); M = E2.Modul2(D, A)
    mt = {E2.nama(v): M.jalan(v) for v in E2.SEMUA}
    V = {}

    def var(g):
        if g not in V: V[g] = gabung(E, [(mt[E2.nama(v)], w) for v, w in g[0]] if g[0] else None, g[1], g[2])
        return V[g]
    J = var(JUARA); cek = B.ke_inti(V2.trades(D, A, F))
    print(f"juara identik: n {len(J)} vs {len(cek)}, selisih {sum(x['r'] for x in J) - sum(x['r'] for x in cek):+.3f}R")
    uji, uj, pilih, hasil = [], [], [], dict(jendela=[], mode="admisi" if admisi else "grid")
    for a1, b0, b1 in JEN:
        if admisi:
            ok = []
            for v in [E2.PDR] + E2.BARU:
                r = np.array([E2.r_bersih(x) for x in mt[E2.nama(v)] if time.gmtime(int(x["t1"])).tm_year <= a1])
                tt = r.mean() / r.std(ddof=1) * np.sqrt(len(r)) if len(r) >= 100 else 0
                print(f"   admisi <= {a1} {E2.nama(v):<14} n {len(r)} rata {r.mean() if len(r) else 0:+.3f} t {tt:+.2f}")
                if len(r) >= 100 and r.mean() > 0 and tt >= 2.0: ok.append((v, 0.5))
            grid = [(tuple(ok) or None, rz, k) for rz in REZ for k in KUN]
        else:
            grid = [(mo, rz, k) for mo in MODUL for rz in REZ for k in KUN]
        sk = {(g, r): skor(var(g), a1, r) for g in grid for r in RIS}
        best = max(sk, key=lambda q: sk[q]); g, r = best; pilih.append(best)
        print(f"pilih <= {a1}: {nama(g, r)} skor {sk[best]} | juara@0,5 {skor(J, a1, 0.5)}  ({time.time() - t:.0f} dtk, {len(V)} varian)")
        for q in sorted(sk, key=lambda q: sk[q], reverse=True)[1:5]: print(f"      runner-up {nama(*q)} {sk[q]}")
        tu, tj = skala(potong(var(g), b0, b1), r), potong(J, b0, b1); uji += tu; uj += tj
        sp, sj = inti.nilai(tu, 0.5, minggu_min=B.MINGGU_MIN), inti.nilai(tj, 0.5, minggu_min=B.MINGGU_MIN)
        print(f"   uji {b0}-{b1}: penantang {ringkas(sp)}\n              juara     {ringkas(sj)}\n   thn pen {sp['thn']} | juara {sj['thn']}")
        hasil["jendela"].append(dict(pilih=a1, uji=f"{b0}-{b1}", varian=nama(g, r), pen_thn=sp["thn"], jua_thn=sj["thn"]))
    sp = inti.nilai(uji, 0.5, minggu_min=B.MINGGU_MIN, t1_mulai=B.T1_MULAI); sj = inti.nilai(uj, 0.5, minggu_min=B.MINGGU_MIN, t1_mulai=B.T1_MULAI)
    print(f"\nWF disambung 2018-26 (risiko terpilih): penantang {ringkas(sp)}\n   {lolos_str(sp)}\n   tahun {sp['thn']}")
    print(f"                       juara @0,5 {ringkas(sj)}\n   tahun {sj['thn']}")
    t18 = calendar.timegm((2018, 1, 1, 0, 0, 0)); mentah = []
    for (g, r), (a1, b0, b1) in zip(pilih, JEN): mentah += potong(var(g), b0, b1)
    G = SG.banding([(int(x["t1"]), x["r"]) for x in uj], [(int(x["t1"]), x["r"]) for x in mentah], t18, None)
    GS = SG.banding([(int(x["t1"]), x["r"] - B.STRES) for x in uj], [(int(x["t1"]), x["r"] - B.STRES) for x in mentah], t18, None)
    ss = inti.nilai([dict(x, r=x["r"] - B.STRES * r_ / 0.5) for x, r_ in
                     [(x, r) for (g, r), (a1, b0, b1) in zip(pilih, JEN) for x in skala(potong(var(g), b0, b1), r)]],
                    0.5, t1_mulai=B.T1_MULAI, minggu_min=B.MINGGU_MIN)
    print(f"P_rasio {G['P_rasio_lebih_baik']} P_R {G['P_R_lebih_baik']} pen {G['penantang']} juara {G['juara']}\n"
          f"stres -0,03: P_rasio {GS['P_rasio_lebih_baik']} | WF stres {ringkas(ss)}\n   tahun stres {ss['thn']}")
    hasil.update(wf=ringkas(sp), wf_thn=sp["thn"], wf_lolos=sp["lolos"], juara=ringkas(sj), P_rasio=G["P_rasio_lebih_baik"],
                 P_R=G["P_R_lebih_baik"], P_rasio_stres=GS["P_rasio_lebih_baik"], wf_stres=ringkas(ss), wf_stres_lolos=ss["lolos"],
                 wf_stres_thn=ss["thn"], pilihan=[nama(g, r) for g, r in pilih])
    g, r = pilih[-1]; fin = var(g)
    print(f"\nVERSI FINAL (pilih <= 2023): {nama(g, r)}")
    for a in ("2005-01-01", "2015-01-01"):
        s = inti.nilai(fin, r, a, None, B.MINGGU_MIN, B.T1_MULAI)
        print(f"  sejak {a}: final {ringkas(s)}\n     thn {s['thn']}")
        hasil[f"final_{a[:4]}"] = dict(ringkas=ringkas(s), lolos=s["lolos"], thn=s["thn"])
    sst = inti.nilai([dict(x, r=x["r"] - B.STRES) for x in fin], r, "2015-01-01", None, B.MINGGU_MIN, B.T1_MULAI)
    print(f"  final stres -0,03 2015-26: {ringkas(sst)}\n     thn {sst['thn']}")
    hasil["final"] = nama(g, r); hasil["final_stres_2015"] = ringkas(sst)
    if not admisi:
        print("\nTetangga final (2015-26, risiko sama; ganti satu komponen):")
        for g2 in [(m2, g[1], g[2]) for m2 in MODUL] + [(g[0], z, g[2]) for z in REZ] + [(g[0], g[1], k) for k in KUN]:
            if g2 == g: continue
            s = inti.nilai(var(g2), r, "2015-01-01", None, B.MINGGU_MIN, B.T1_MULAI); print(f"  {nama(g2):<70} {ringkas(s)}")
    if out_json: json.dump(hasil, open(out_json, "w"), indent=1, default=float)
    return hasil


if __name__ == "__main__":
    arg = [a for a in sys.argv[1:] if not a.startswith("--")]
    utama("--admisi" in sys.argv, arg[0] if arg else None)
