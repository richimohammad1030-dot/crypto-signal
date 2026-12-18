"""PUSH 18 Des 2026 — serang T7 (runtun 12 -> <= 10) dan T1 2023 pada LINTAS F012 0,5 + F026 0,5 (versi WF terbaik 9 Des).
=== PRA-REGISTRASI (ditulis sebelum run; grid tidak diubah setelah melihat hasil) ===
Diagnosis (push_2026_12_18_diag.py): runtun 12 di Agu 2023 berisi 5 rugi kecil (-0,02..-0,14R, kunci/BE yang kalah oleh biaya)
  dan 2023 minus karena SUSULAN (-7,2R; USDCAD -6,8R). Pelajaran XAU #109b: KUNCI SAAT RUNTUN dengan level kunci BERSIH.
Lapisan (semua kausal: status runtun hanya dari trade yang sudah TUTUP sebelum t0 trade berikutnya):
  L0  tanpa lapisan
  JEDA k: inti.jeda_beruntun (lewati setelah k rugi sampai trade bayangan menang), k in 5..9
  KR kr/b/k/bersih: setelah kr rugi beruntun, trade berikutnya memakai kunci (harga capai +b R -> SL ke +k R, aktif candle berikutnya;
      bersih = level k + biaya sehingga hasil bersih = +k R) sampai ada trade menang. kr in 2..6, b in {0,3 0,5 0,75}, k in {0,05 0,15}.
      PENDEKATAN (jujur): trade LINTAS = rata-rata bobot dua ansambel; bila kunci terpicu sebelum t1 ansambel, hasil = ukuran efektif
      (rata-rata w varian) x hasil kunci di jalur trade dasar (H1). Parsial yang sudah diambil varian diabaikan (pesimis untuk pemenang).
  Bobot lintas wa in {0,33 0,5 0,67} ikut dipilih (T1): seleksi per jendela WF memakai W.skor di IS 2015..a1 (stres 0,05R, T8 keras).
Dilaporkan: pilihan WF (jujur) + tiap lapisan tetap pada wa 0,5 (info, kontaminasi = melihat tahun uji)."""
import os, sys, time, pickle, json, calendar, heapq
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import t7_keluar_fx as T
import inti
W = __import__("wf_ansambel_fx_2026-12-06"); A = __import__("wf_f026_fx_2026-12-09"); L = __import__("wf_lintas_fx_2026-12-09")

KR = [2, 3, 4, 5, 6]; BB = [0.3, 0.5, 0.75]; KK = [0.05, 0.15]; BERSIH = [False, True]; JEDA = [5, 6, 7, 8, 9]; WA = [0.33, 0.5, 0.67]


def picu(x, jalur, b, k, bersih):
    """(t_out, r_kunci) bila kunci b/k terpicu di jalur trade dasar, else None."""
    Tt, O, H, Lo, C = jalur(x)
    if len(Tt) < 2: return None
    e, d, r0 = x["e"], x["d"], x["r0"]; biaya = x.get("sp", 0.0) + T.SLIP
    fav = (H - e) / r0 if d == 1 else (e - Lo) / r0
    adv = (Lo - e) / r0 if d == 1 else (e - H) / r0
    opn = (O - e) * d / r0
    lv = k + biaya if bersih else k
    fav = fav.copy(); fav[0] = -np.inf          # candle isi tidak dipakai (anti-optimis)
    reach = np.flatnonzero(fav >= b)
    if not len(reach) or reach[0] + 1 >= len(Tt): return None
    for j in range(reach[0] + 1, len(Tt)):
        if opn[j] <= lv: return int(Tt[j]), max(opn[j], -1.0) - biaya
        if adv[j] <= lv: return int(Tt[j]), lv - biaya
    return None


def kunci_runtun(tr, ukA, ukB, wa, PC, kr):
    semua = sorted(tr, key=lambda x: x["t0"]); out = []; tutup = []; runtun = 0
    for i, x in enumerate(semua):
        while tutup and tutup[0][0] < x["t0"]:
            runtun = runtun + 1 if heapq.heappop(tutup)[2] < 0 else 0
        y = x
        if runtun >= kr:
            key = (x["pair"], x["t0"], x["strat"]); p = PC.get(key)
            if p is not None and p[0] < x["t1"]:
                s = wa * ukA.get(key, 0.0) + (1 - wa) * ukB.get(key, 0.0)
                y = dict(x, r=s * p[1], t1=max(p[0] + 1, x["t0"] + 1), kunci=1)
        out.append(y); heapq.heappush(tutup, (y["t1"], i, float(y["r"])))
    return sorted(out, key=lambda z: z["t1"])


def terapkan(tr, w, lap, wa, d, PCs):
    if lap == "L0": return tr
    if lap[0] == "J": return inti.jeda_beruntun(tr, lap[1])
    _, kr, b, k, bs = lap
    return kunci_runtun(tr, d["ukuran"][w]["A"], d["ukuran"][w]["B"], wa, PCs[(b, k, bs)], kr)


if __name__ == "__main__":
    import fx as BANK, signifikansi as SG
    t_ = time.time(); d = pickle.load(open("/tmp/fxpush/lintas.pkl", "rb")); data = BANK.muat(None)[0]; jalur = T.pembuat_jalur(data)
    bk = {(x["pair"], x["t0"], x["strat"]): x for x in d["base"]}
    PCs = {}
    for b in BB:
        for k in KK:
            for bs in BERSIH:
                PCs[(b, k, bs)] = {key: picu(x, jalur, b, k, bs) for key, x in bk.items()}
    print("picu siap", f"{time.time()-t_:.0f} dtk", flush=True)
    LAP = ["L0"] + [("J", k) for k in JEDA] + [("K", kr, b, k, bs) for kr in KR for b in BB for k in KK for bs in BERSIH]
    nm = lambda lap, wa: f"wa{wa} " + (lap if lap == "L0" else (f"jeda{lap[1]}" if lap[0] == "J" else f"KR{lap[1]} b{lap[2]} k{lap[3]}{' bersih' if lap[4] else ''}"))
    hasil_uji, skor = {}, {}
    for wa in WA:
        for w, (a1, b0, b1) in enumerate(d["jendela"]):
            tr0 = L.campur(d["pil"][w][0], d["pil"][w][1], wa)
            for lap in LAP:
                tr = terapkan(tr0, w, lap, wa, d, PCs)
                skor[(nm(lap, wa), w)] = W.skor(tr, 2015, a1)
                hasil_uji.setdefault(nm(lap, wa), []).extend([x for x in tr if b0 <= inti.tahun(x["t0"]) <= b1])
    print("grid", len(hasil_uji), f"{time.time()-t_:.0f} dtk", flush=True)
    t19 = calendar.timegm((2019, 1, 1, 0, 0, 0)); t23 = calendar.timegm((2023, 1, 1, 0, 0, 0))
    uj = [x for x in d["base"] if 2019 <= inti.tahun(x["t0"]) <= 2026]
    ref = sorted(hasil_uji["wa0.5 L0"], key=lambda z: z["t1"])

    def lapor(tag, uji, akhir_persen=None):
        uji = sorted(uji, key=lambda z: z["t1"]); l1, s1 = W.ring(tag, uji); l2, s2 = W.ring("   stres", uji, None, None, W.STRES)
        P = {}
        for nmP, mul, s, rf in (("2019+", t19, 0.0, uj), ("2019+ stres", t19, W.STRES, uj), ("2023+", t23, 0.0, uj), ("2023+ stres", t23, W.STRES, uj),
                                ("vsLINTAS 2019+", t19, 0.0, ref)):
            P[nmP] = SG.banding([(x["t1"], x["r"] - s) for x in rf], [(x["t1"], x["r"] - s) for x in uji], mul, None)["P_rasio_lebih_baik"]
        Lz = s1["lolos"]; t9 = P["2019+"] >= 0.90 and P["2023+"] >= 0.90 and (akhir_persen is None or s1["persen"] >= 0.7 * akhir_persen)
        lol = dict(T1=Lz["T1"], T2=bool(t9 and Lz["T1"]), T3=Lz["T3"], T4=Lz["T4"], T5=Lz["T5"], T6=Lz["T6"], T7=Lz["T7"], T8=Lz["T8"], T9=t9)
        print(l1); print("   %/tahun", A.per_tahun(uji)); print(l2, "\n   stres %/thn", A.per_tahun(uji, W.STRES)); print("   P_rasio", P)
        print("   TARGET WF", lol, "| T1 stres", not s2["minus"], "| lolos", sum(lol.values()), "/9", flush=True)
        return dict(lolos=lol, wf=dict(wr=round(s1["wr"], 3), pf=round(s1["pf"], 3), persen=round(s1["persen"], 1), dd=round(s1["dd"], 1),
                    runtun=s1["beruntun"], mgg=round(s1["mgg"], 2), minus=s1["minus"], thn=A.per_tahun(uji)), P=P,
                    stres=dict(pf=round(s2["pf"], 3), minus=s2["minus"], runtun=s2["beruntun"], thn=A.per_tahun(uji, W.STRES)))
    out = {}
    # (1) pilihan WF jujur: tiap jendela pilih kombinasi terbaik di IS; tiga ruang pilihan terdaftar
    ruang = {"WF-KR+JEDA (wa 0,5)": [n for n in hasil_uji if n.startswith("wa0.5 ")],
             "WF-wa saja": [f"wa{wa} L0" for wa in WA],
             "WF-semua (wa x lapisan)": list(hasil_uji)}
    for rn, kand in ruang.items():
        uji, pil = [], []
        for w, (a1, b0, b1) in enumerate(d["jendela"]):
            ok = [n for n in kand if skor[(n, w)] is not None]
            best = max(ok, key=lambda n: skor[(n, w)]); pil.append(best)
            wa = float(best.split()[0][2:]); lap = next(l for l in LAP if nm(l, wa) == best)
            tr = terapkan(L.campur(d["pil"][w][0], d["pil"][w][1], wa), w, lap, wa, d, PCs)
            uji += [x for x in tr if b0 <= inti.tahun(x["t0"]) <= b1]
        print("\n==", rn, "pilihan per jendela:", pil)
        out[rn] = dict(pilihan=pil, **lapor(rn, uji))
    # (2) info: tiap lapisan tetap (bukan pilihan WF) — ringkas
    print("\n== INFO lapisan tetap (melihat uji = kontaminasi; hanya untuk peta tetangga)")
    info = []
    for n, uji in hasil_uji.items():
        s = inti.nilai(uji, W.R, None, None, 3.0); s2 = inti.nilai([dict(x, r=x["r"] - W.STRES) for x in uji], W.R, None, None, 3.0)
        info.append((n, s["minus"], s["beruntun"], round(s["mgg"], 2), round(s["persen"], 1), round(s["dd"], 1), round(s["pf"], 3), s2["minus"], s2["beruntun"], A.per_tahun(uji).get(2023)))
    info.sort(key=lambda z: (len(z[1]), z[2] > 10, -z[4]))
    for z in info[:40]: print("  ", z)
    out["info_top40"] = info[:40]; out["info_n"] = len(info)
    out["info_lolos_T1_T7_T8"] = [z for z in info if not z[1] and z[2] <= 10 and z[3] >= 3.0]
    json.dump(out, open(os.path.join(HERE, "hasil_push_2026_12_18_t7t1.json"), "w"), indent=1, default=str)
    print(f"selesai {time.time()-t_:.0f} dtk")
