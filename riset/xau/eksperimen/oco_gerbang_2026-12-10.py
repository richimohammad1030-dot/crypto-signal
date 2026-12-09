"""#117 (10 Des 2026) GERBANG OCO ADAPTIF lebih cepat — aksi ATURAN H (live v2 rugi 2 minggu: OCO 7 SL + 1 kecil dari 8 trade
sejak 30 Nov, runtun = rekor historis 8) dan T2 (adaptif terhadap edge di level strategi). Arah sesuai keputusan pemilik
7 Des (B-XAU-ARAH disetujui: alihkan sesi rutin ke T2/T9 + kebenaran data; T1 lewat saringan malam).

Juara = LIVE v2 + revenge (mesin_v2.trades): OCO aktif hari d bila PF bersih OCO bayangan 365 h >= 1,2 (min 8).
Hipotesis: jendela 365 h terlalu lambat; saat OCO memasuki runtun kalah, bot baru kembali ke mesin dasar berbulan-bulan kemudian.
Grid PRA-REGISTRASI (ditulis sebelum hasil, 14 varian):
  PF  : hari {90, 180, 365} x ambang {1,1 1,2 1,3} (min 8)                      -> 9 (termasuk juara 365/1,2)
  RUN : juara + OCO mati setelah N SL OCO bayangan beruntun, hidup lagi setelah 1 menang bayangan; N {4, 6, 8}  -> 3
  DUA : PF365 >= 1,2 DAN PF90 >= {0,8 1,0}                                         -> 2
Revenge dihitung ulang dari trade nyata tiap varian (ATURAN J). Biaya 0,40 USD/r0; stres +0,03 R/trade. Data = Dukascopy saja
(#116: riwayat Setra bergeser 17 jam). WF anchored (PROSEDUR langkah 2): pilih <= 2014/16/18/20/22/24, uji 2 tahun berikutnya;
skor IS = (-tahun minus sejak 2015, rasio R/DD). Laporan: disambung 2015-2026, P_rasio vs juara (signifikansi.banding).
Pemakaian: python oco_gerbang_2026-12-10.py [out.json] [--ekor xau_setra.json]"""
import json, os, sys, time, calendar
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path[:0] = [HERE, os.path.join(REPO, "riset"), os.path.join(REPO, "riset", "massal")]
import mesin_v2 as V2, audit_mesin as m
import signifikansi as SG
import xau as MX

RISIKO, BIAYA, STRES = 0.5, 0.40, 0.03
ts = lambda s: calendar.timegm(time.strptime(s, "%Y-%m-%d"))


def gerbang(T, oco, var):
    oc = sorted(oco, key=lambda x: x["t1"]); r = [(x["R"] - BIAYA / x["r0"]) * x.get("w_oco", 1.0) for x in oc]
    t1s = [x["t1"] for x in oc]
    ot = (t1s, np.cumsum([max(v, 0) for v in r]), np.cumsum([max(-v, 0) for v in r]))
    jam07 = sorted({int(t) for t in T if (int(t) // 3600) % 24 == 23}); aktif = {}
    import bisect
    for t in jam07:
        tt = t + 3600
        pf365 = V2._pf_jendela(*ot, tt, 365, 8)
        if var[0] == "PF":
            pf = V2._pf_jendela(*ot, tt, var[1], 8); a = pf is not None and pf >= var[2]
        else:
            a = pf365 is not None and pf365 >= 1.2
            if var[0] == "DUA":
                pf90 = V2._pf_jendela(*ot, tt, 90, 8); a = a and (pf90 is None or pf90 >= var[1])
            if var[0] == "RUN":
                j = bisect.bisect_left(t1s, tt); n = 0
                while j - 1 - n >= 0 and r[j - 1 - n] < 0: n += 1
                a = a and n < var[1]
        aktif[t // 86400] = a
    return aktif


def rakit(D, A, base, oco, aktif):
    T = D[0]; hari = lambda x: int(T[x["ip"]] // 86400)
    out = [x for x in base if not aktif.get(hari(x), False)] + [dict(x, w=x.get("w_oco", 1.0)) for x in oco if aktif.get(hari(x), False)]
    out = [x for x in out if x["w"] > 0]
    out = out + V2.revenge(D, A, out); out.sort(key=lambda x: x["t0"])
    return out


def seri(tr, stres=0.0):
    return [(int(x["t1"]), ((x["R"] - BIAYA / x["r0"]) - stres) * x["w"]) for x in tr]


def metrik(s, a, b):
    s = [(t, R) for t, R in s if a <= t < b]
    if not s: return dict(n=0)
    R = np.array([v for _, v in s]); c = np.cumsum(R); dd = float((np.maximum.accumulate(np.concatenate([[0], c]))[1:] - c).max())
    th = {}
    for t, v in s: th.setdefault(time.gmtime(t).tm_year, 0.0); th[time.gmtime(t).tm_year] += v
    yrs = (b - a) / 86400 / 365.25
    p = R[R > 0].sum(); q = -R[R < 0].sum(); run = mx = 0
    for v in R:
        run = run + 1 if v < 0 else 0; mx = max(mx, run)
    return dict(n=len(R), pf=round(p / q, 3) if q else 9, wr=round(float((R > 0).mean()), 3), pthn=round(R.sum() / yrs * RISIKO, 2),
                dd=round(dd * RISIKO, 1), runtun=mx, rasio=round(R.sum() / max(dd, 1), 2),
                minus=[y for y, v in sorted(th.items()) if v < 0], th={y: round(v * RISIKO, 1) for y, v in sorted(th.items())})


# BAGIAN 2 (#118, pra-registrasi setelah analisis oco_sl_cepat_2026-12-10: OCO LAWAN tren EMA200 H1 lebih buruk di 2005-21
# -0,198 vs -0,002 DAN 2022-26 -0,025 vs +0,181 R/trade): sisi OCO lawan tren berbobot {0,5 0} (gerbang PF dihitung dari OCO
# berbobot itu sendiri) x gerbang {365/1,2 (live), DUA 1,0} = 4 varian + juara. Jalankan dengan --searah.
GRID = ([("PF", h, a) for h in (90, 180, 365) for a in (1.1, 1.2, 1.3)] + [("RUN", n) for n in (4, 6, 8)]
        + [("DUA", 0.8), ("DUA", 1.0)])
JUARA = ("PF", 365, 1.2)

if __name__ == "__main__":
    D, A, F = MX.muat(None)
    if "--ekor" in sys.argv:          # tambah candle Setra SETELAH candle Dukascopy terakhir (cek geser 10 Des: Setra Okt-Des = Dukascopy/live)
        ek = [r for r in json.load(open(sys.argv[sys.argv.index("--ekor") + 1])) if r[0] > D[0][-1]]
        D = [np.concatenate([D[k], [r[k] for r in ek]]) for k in range(5)]
        A = np.array(m.atr(list(D[2]), list(D[3]), list(D[4]), m.gb.ATR_N)); F = m.fitur(D, A)
        sys.argv = [a for i, a in enumerate(sys.argv) if a != "--ekor" and sys.argv[i - 1] != "--ekor"]
    D = tuple(D); T = D[0]
    print("data", time.strftime("%Y-%m-%d", time.gmtime(T[0])), "s.d.", time.strftime("%Y-%m-%d %H:%M", time.gmtime(T[-1])), len(T))
    out0, base, oco, akt0 = V2.trades(D, A, F, rinci=True)
    if "--searah" in sys.argv:
        sys.argv.remove("--searah"); C = D[4]; E200 = m.ema(C, 200)
        tren = lambda x: 1 if C[x["ip"]] > E200[x["ip"]] else -1
        OC = {1.0: oco}
        for wl in (0.5, 0.0): OC[wl] = [dict(x, w_oco=1.0 if x["d"] == tren(x) else wl) for x in oco]
        GRID[:] = [(wl, g) for wl in (1.0, 0.5, 0.0) for g in (("PF", 365, 1.2), ("DUA", 1.0))]
        JUARA = (1.0, ("PF", 365, 1.2))
        hasil = {}
        for v in GRID:
            ak = gerbang(T, OC[v[0]], v[1]); tr = rakit(D, A, base, OC[v[0]], ak)
            hasil[v] = dict(tr=tr, s=seri(tr), ss=seri(tr, STRES), hari_oco=sum(ak.values()))
    else:
        hasil = None
    for v in (GRID if hasil is None else []):
        hasil = hasil or {}
        ak = gerbang(T, oco, v); tr = rakit(D, A, base, oco, ak)
        hasil[v] = dict(tr=tr, s=seri(tr), ss=seri(tr, STRES), hari_oco=sum(ak.values()))
    j = hasil[JUARA]
    print("cek juara = mesin_v2.trades:", len(j["tr"]), "vs", len(out0), "selisih R", round(sum(x["R"] * x["w"] for x in j["tr"]) - sum(x["R"] * x["w"] for x in out0), 4))
    akhir = int(T[-1]) + 1; lap = {"grid": [str(v) for v in GRID]}
    # data penuh (informasi)
    print("\n== Data penuh 2015-skrg (informasi, BUKAN seleksi) ==")
    for v in GRID:
        mt = metrik(hasil[v]["s"], ts("2015-01-01"), akhir); ms = metrik(hasil[v]["ss"], ts("2015-01-01"), akhir)
        m22 = metrik(hasil[v]["s"], ts("2022-01-01"), akhir)
        print(f"{str(v):<18} hariOCO {hasil[v]['hari_oco']:>4} PF {mt['pf']} WR {mt['wr']} %/thn {mt['pthn']} DD {mt['dd']}% runtun {mt['runtun']} "
              f"minus {mt['minus']} stres minus {ms['minus']} | 2022+ %/thn {m22['pthn']} DD {m22['dd']} | 2026 {mt['th'].get(2026)}")
        lap[str(v)] = dict(penuh=mt, stres=ms, oos2022=m22, hari_oco=hasil[v]["hari_oco"])
    # WF anchored
    print("\n== Walk-forward anchored ==")
    wf, wfs, pilih = [], [], []
    for Y in (2014, 2016, 2018, 2020, 2022, 2024):
        a_is, b_is = ts("2005-01-01"), ts(f"{Y + 1}-01-01"); a_os, b_os = b_is, min(ts(f"{Y + 3}-01-01"), akhir)
        def skor(v):
            mt = metrik(hasil[v]["s"], a_is, b_is)
            return (-len([y for y in mt["minus"] if y >= 2015]), mt["rasio"], v == JUARA)
        best = max(GRID, key=skor); pilih.append((Y, str(best), skor(best)))
        wf += [x for x in hasil[best]["s"] if a_os <= x[0] < b_os]; wfs += [x for x in hasil[best]["ss"] if a_os <= x[0] < b_os]
        print(f"pilih <= {Y}: {best} skor {skor(best)}  (juara {skor(JUARA)})")
    a0 = ts("2015-01-01")
    mw, mj = metrik(wf, a0, akhir), metrik(hasil[JUARA]["s"], a0, akhir)
    mws, mjs = metrik(wfs, a0, akhir), metrik(hasil[JUARA]["ss"], a0, akhir)
    sg = SG.banding([x for x in hasil[JUARA]["s"] if x[0] >= a0], wf, a0, akhir)
    sgs = SG.banding([x for x in hasil[JUARA]["ss"] if x[0] >= a0], wfs, a0, akhir)
    print("WF disambung 2015+:", mw); print("juara 2015+       :", mj)
    print("WF stres:", mws["pf"], mws["pthn"], mws["dd"], mws["minus"], "| juara stres:", mjs["pf"], mjs["pthn"], mjs["dd"], mjs["minus"])
    print("P_rasio", sg["P_rasio_lebih_baik"], "P_R", sg["P_R_lebih_baik"], "| stres P_rasio", sgs["P_rasio_lebih_baik"])
    # 2022+ khusus (satu-satunya rezim OCO aktif)
    sg22 = SG.banding([x for x in hasil[JUARA]["s"] if x[0] >= ts("2023-01-01")], [x for x in wf if x[0] >= ts("2023-01-01")], ts("2023-01-01"), akhir)
    print("P_rasio 2023+ (jendela uji yang OCO aktif):", sg22["P_rasio_lebih_baik"])
    lap.update(wf=dict(pilih=pilih, wf=mw, juara=mj, wf_stres=mws, juara_stres=mjs, P=sg, P_stres=sgs, P_2023=sg22))
    if len(sys.argv) > 1:
        json.dump(lap, open(sys.argv[1], "w"), indent=1, default=str)
