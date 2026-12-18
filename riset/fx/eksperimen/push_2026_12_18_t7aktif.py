"""PUSH 18 Des 2026 (b) — KUNCI SAAT RUNTUN versi AKTIF (pra-registrasi, ditulis setelah run push_2026_12_18_t7t1.py).
Pengamatan run (a): kunci hanya untuk trade BARU setelah kr rugi tidak bisa menembus runtun 11 (semua 180 kombinasi tetap >= 11),
karena runtun FX terdiri dari trade yang dibuka BERSAMAAN (banyak pair, Agu 2023) sebelum rugi ke-kr tutup.
Versi aktif (sama seperti bot live yang menggeser SL posisi terbuka): saat rugi ke-kr TUTUP pada waktu tc, semua posisi yang masih
TERBUKA ikut memakai kunci mulai candle yang dibuka setelah tc (candle yang memuat tc tidak dipakai; pesimis), dan trade baru selama
mode runtun juga. Mode berakhir saat ada trade menang tutup (posisi yang sudah dikunci tetap dikunci).
Simulasi berbasis peristiwa (tutup trade diproses urut waktu; hasil kunci mengubah waktu tutup -> antrean diperbarui).
Grid sama dengan (a): kr 2..6, b {0,3 0,5 0,75}, k {0,05 0,15}, bersih/tidak, wa {0,33 0,5 0,67}; pilihan WF di IS (W.skor).
PENDEKATAN ukuran efektif sama dengan (a) (rata-rata w varian; untuk F012 cenderung melebihkan ukuran ±20-30%: hasil kunci
kecil ikut terbesar-kan -> sedikit optimis bila kunci positif)."""
import os, sys, time, pickle, json, calendar, heapq
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import t7_keluar_fx as T
import inti
W = __import__("wf_ansambel_fx_2026-12-06"); A = __import__("wf_f026_fx_2026-12-09"); L = __import__("wf_lintas_fx_2026-12-09")
G = __import__("push_2026_12_18_t7t1")


def picu_dari(x, jalur, b, k, bersih, ta):
    Tt, O, H, Lo, C = jalur(x)
    if len(Tt) < 2: return None
    i_a = max(1, int(np.searchsorted(Tt, ta, "right")))          # candle penuh setelah aktivasi; candle isi tidak dipakai
    if i_a >= len(Tt) - 1: return None
    e, d, r0 = x["e"], x["d"], x["r0"]; biaya = x.get("sp", 0.0) + T.SLIP
    fav = (H - e) / r0 if d == 1 else (e - Lo) / r0
    adv = (Lo - e) / r0 if d == 1 else (e - H) / r0
    opn = (O - e) * d / r0
    lv = k + biaya if bersih else k
    reach = np.flatnonzero(fav[i_a:] >= b)
    if not len(reach): return None
    j0 = i_a + reach[0] + 1
    for j in range(j0, len(Tt)):
        if opn[j] <= lv: return int(Tt[j]), max(opn[j], -1.0) - biaya
        if adv[j] <= lv: return int(Tt[j]), lv - biaya
    return None


def aktif(tr, ukA, ukB, wa, bk, jalur, kr, b, k, bs, memo):
    tr = sorted(tr, key=lambda x: x["t0"]); n = len(tr)
    r = [float(x["r"]) for x in tr]; t1 = [int(x["t1"]) for x in tr]; ver = [0] * n; kun = [False] * n
    q = []; i = 0; runtun = 0; mode = False; buka = set()

    def kunci(idx, ta):
        x = tr[idx]; key = (x["pair"], x["t0"], x["strat"]); bx = bk.get(key)
        kun[idx] = True
        if bx is None or bx.get("e") is None: return
        mk = (key, b, k, bs, ta); p = memo.get(mk, "?")
        if p == "?": p = memo[mk] = picu_dari(bx, jalur, b, k, bs, ta)
        if p is not None and p[0] < t1[idx]:
            s = wa * ukA.get(key, 0.0) + (1 - wa) * ukB.get(key, 0.0)
            r[idx] = s * p[1]; t1[idx] = max(p[0] + 1, x["t0"] + 1); ver[idx] += 1; heapq.heappush(q, (t1[idx], idx, ver[idx]))
    while i < n or q:
        if i < n and (not q or tr[i]["t0"] <= q[0][0]):
            idx = i; i += 1; heapq.heappush(q, (t1[idx], idx, 0)); buka.add(idx)
            if mode: kunci(idx, tr[idx]["t0"])
            continue
        tc, idx, v = heapq.heappop(q)
        if v != ver[idx] or idx not in buka: continue
        buka.discard(idx)
        if r[idx] < 0:
            runtun += 1
            if runtun >= kr and not mode:
                mode = True
                for o in list(buka):
                    if not kun[o]: kunci(o, tc)
        else:
            runtun = 0; mode = False
    return sorted([dict(x, r=r[j], t1=t1[j]) for j, x in enumerate(tr)], key=lambda z: z["t1"])


if __name__ == "__main__":
    import fx as BANK, signifikansi as SG
    t_ = time.time(); d = pickle.load(open("/tmp/fxpush/lintas.pkl", "rb")); data = BANK.muat(None)[0]; jalur = T.pembuat_jalur(data)
    bk = {(x["pair"], x["t0"], x["strat"]): x for x in d["base"]}; memo = {}
    LAP = ["L0"] + [(kr, b, k, bs) for kr in G.KR for b in G.BB for k in G.KK for bs in G.BERSIH]
    nm = lambda lap, wa: f"wa{wa} " + ("L0" if lap == "L0" else f"AKTIF kr{lap[0]} b{lap[1]} k{lap[2]}{' bersih' if lap[3] else ''}")
    def terap(tr, w, lap, wa):
        if lap == "L0": return tr
        return aktif(tr, d["ukuran"][w]["A"], d["ukuran"][w]["B"], wa, bk, jalur, *lap, memo)
    hasil_uji, skor, penuh = {}, {}, {}
    for wa in G.WA:
        for w, (a1, b0, b1) in enumerate(d["jendela"]):
            tr0 = L.campur(d["pil"][w][0], d["pil"][w][1], wa)
            for lap in LAP:
                tr = terap(tr0, w, lap, wa); skor[(nm(lap, wa), w)] = W.skor(tr, 2015, a1)
                hasil_uji.setdefault(nm(lap, wa), []).extend([x for x in tr if b0 <= inti.tahun(x["t0"]) <= b1])
                if w == len(d["jendela"]) - 1: penuh[nm(lap, wa)] = tr
        print("wa", wa, f"{time.time()-t_:.0f} dtk", flush=True)
    t19 = calendar.timegm((2019, 1, 1, 0, 0, 0)); t23 = calendar.timegm((2023, 1, 1, 0, 0, 0))
    uj = [x for x in d["base"] if 2019 <= inti.tahun(x["t0"]) <= 2026]; ref = sorted(hasil_uji["wa0.5 L0"], key=lambda z: z["t1"])

    def lapor(tag, uji, akhir):
        uji = sorted(uji, key=lambda z: z["t1"]); l1, s1 = W.ring(tag, uji); l2, s2 = W.ring("   stres", uji, None, None, W.STRES)
        la, sa = W.ring("   versi terakhir data penuh", akhir, "2015-06-01")
        P = {}
        for nmP, mul, s, rf in (("2019+", t19, 0.0, uj), ("2019+ stres", t19, W.STRES, uj), ("2023+", t23, 0.0, uj), ("2023+ stres", t23, W.STRES, uj),
                                ("vsLINTAS 2019+", t19, 0.0, ref), ("vsLINTAS 2019+ stres", t19, W.STRES, ref)):
            P[nmP] = SG.banding([(x["t1"], x["r"] - s) for x in rf], [(x["t1"], x["r"] - s) for x in uji], mul, None)["P_rasio_lebih_baik"]
        Lz = s1["lolos"]; t9 = P["2019+"] >= 0.90 and P["2023+"] >= 0.90 and s1["persen"] >= 0.7 * sa["persen"]
        lol = dict(T1=Lz["T1"], T2=bool(t9 and Lz["T1"]), T3=Lz["T3"], T4=Lz["T4"], T5=Lz["T5"], T6=Lz["T6"], T7=Lz["T7"], T8=Lz["T8"], T9=t9)
        nk = sum(1 for x in uji if x.get("t1") is not None) ; print(l1); print(l2); print(la); print("   P_rasio", P)
        print("   TARGET WF", lol, "| T1 stres", not s2["minus"], "| runtun stres", s2["beruntun"], "| lolos", sum(lol.values()), "/9", flush=True)
        return dict(lolos=lol, wf=dict(wr=round(s1["wr"], 3), pf=round(s1["pf"], 3), persen=round(s1["persen"], 1), dd=round(s1["dd"], 1),
                    runtun=s1["beruntun"], mgg=round(s1["mgg"], 2), minus=s1["minus"], thn=A.per_tahun(uji)), P=P, penuh_persen=round(sa["persen"], 1),
                    stres=dict(pf=round(s2["pf"], 3), minus=s2["minus"], runtun=s2["beruntun"], thn=A.per_tahun(uji, W.STRES)))
    out = {}
    ruang = {"WF-AKTIF (wa 0,5)": [n for n in hasil_uji if n.startswith("wa0.5 ")], "WF-AKTIF x wa": list(hasil_uji)}
    for rn, kand in ruang.items():
        uji, pil = [], []
        for w, (a1, b0, b1) in enumerate(d["jendela"]):
            ok = [n for n in kand if skor[(n, w)] is not None]; best = max(ok, key=lambda n: skor[(n, w)]); pil.append(best)
            wa = float(best.split()[0][2:]); lap = next(l for l in LAP if nm(l, wa) == best)
            tr = terap(L.campur(d["pil"][w][0], d["pil"][w][1], wa), w, lap, wa); uji += [x for x in tr if b0 <= inti.tahun(x["t0"]) <= b1]
        print("\n==", rn, "pilihan per jendela:", pil)
        out[rn] = dict(pilihan=pil, **lapor(rn, uji, penuh[pil[-1]]))
    print("\n== INFO lapisan tetap (kontaminasi; peta tetangga)")
    info = []
    for n, uji in hasil_uji.items():
        s = inti.nilai(uji, W.R, None, None, 3.0); s2 = inti.nilai([dict(x, r=x["r"] - W.STRES) for x in uji], W.R, None, None, 3.0)
        info.append((n, s["minus"], s["beruntun"], round(s["mgg"], 2), round(s["persen"], 1), round(s["dd"], 1), round(s["pf"], 3), s2["minus"], s2["beruntun"], A.per_tahun(uji).get(2023)))
    info.sort(key=lambda z: (len(z[1]), z[2] > 10, -z[4]))
    for z in info[:30]: print("  ", z)
    import collections; print("sebaran runtun:", sorted(collections.Counter(z[2] for z in info).items()))
    out["info_top30"] = info[:30]; out["info_lolos_T1_T7_T8"] = [z for z in info if not z[1] and z[2] <= 10 and z[3] >= 3.0]
    print("lolos T1+T7+T8 tetap:", len(out["info_lolos_T1_T7_T8"]), "dari", len(info))
    json.dump(out, open(os.path.join(HERE, "hasil_push_2026_12_18_t7aktif.json"), "w"), indent=1, default=str)
    print(f"selesai {time.time()-t_:.0f} dtk")
