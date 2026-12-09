"""SKILL 1 SNR · TAHAP 2 putaran 5 (10 Des 2026): SNR x REZIM. Putaran 3-4: efek zona nyata tetapi bergantung rezim (hilang saat
tren 2022-26). Hipotesis pra-registrasi: zona SWING (D1 = SWD, H4+D1 = SW) di BELAKANG entry MR/KOMBO (support untuk BUY, cermin
SELL, dalam j = 1,0 ATR H1) menaikkan R/trade HANYA saat rezim range (ER20 <= median ER20 trade MR/KOMBO tahun-tahun SEBELUMNYA).
Lulus PAHAM-pakai (syarat masuk ke WF) bila selisih R/trade (di lokasi - di luar) di rezim range > 0 di KETIGA periode 2005-14,
2015-21, 2022-26 DAN lebih besar daripada selisih di rezim tren. Basis = trade dasar v2 (bayangan, semua hari, bobot w_rez*w_mon),
biaya 0,40/r0. Zona tanpa masa depan (skill_snr.bangun: tav <= t0). Bila lolos -> varian bobot di WF (bagian 2 di sesi berikut)."""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, "..", "..", "massal")]
import mesin_v2 as V2, xau as MX, skill_snr as sk, audit_mesin as m
D, A, F = MX.muat(None); D = tuple(D); T = D[0]
out, base, oco, ak = V2.trades(D, A, F, rinci=True)
Z, _ = sk.bangun(D)
arr = lambda zs: {k: np.array([z[k] for z in zs]) for k in ("tav", "exp", "lo", "hi")}
ZZ = dict(SW=arr([z for z in Z if z["jenis"].startswith("SWING")]), SWD=arr([z for z in Z if z["jenis"].startswith("SWING") and z["tf"] == "D1"]))
def ada(S, t, e, d, jr):
    a = (S["tav"] <= t) & (S["exp"] > t)
    return bool((a & ((S["lo"] <= e) & (S["hi"] >= e - jr) if d == 1 else (S["hi"] >= e) & (S["lo"] <= e + jr))).any())
ER = V2.er20_harian(D)
X = [x for x in base if x["strat"] in ("MR", "KOMBO")]
th = {}
for x in X:
    y = m.wib(x["t0"]).year; er = ER.get(V2.tsig(x, T) // 86400)
    x["_y"], x["_er"] = y, er
for y in range(2005, 2027):
    v = [x["_er"] for x in X if x["_y"] < y and x["_er"] is not None]
    th[y] = float(np.median(v)) if len(v) > 150 else None
hasil = {}
for jn in ("SWD", "SW"):
    print(f"\n== {jn} j1,0 ==  (R/trade bersih x bobot; n)")
    for nama, a, b in (("2005-14", 2005, 2014), ("2015-21", 2015, 2021), ("2022-26", 2022, 2026)):
        sel = {}
        for x in X:
            if not (a <= x["_y"] <= b) or th.get(x["_y"]) is None or x["_er"] is None: continue
            rez = "range" if x["_er"] <= th[x["_y"]] else "tren"
            lok = ada(ZZ[jn], x["t0"], x["e"], x["d"], 1.0 * A[x["i0"] - 1])
            sel.setdefault((rez, lok), []).append((x["R"] - 0.40 / x["r0"]) * x["w"])
        r = {k: (np.mean(v), len(v)) for k, v in sel.items()}
        dr = r[("range", True)][0] - r[("range", False)][0]; dt_ = r[("tren", True)][0] - r[("tren", False)][0]
        hasil[(jn, nama)] = (dr, dt_)
        print(f"{nama}: RANGE lok {r[('range', True)][0]:+.3f} (n{r[('range', True)][1]}) luar {r[('range', False)][0]:+.3f} (n{r[('range', False)][1]}) selisih {dr:+.3f}"
              f" | TREN lok {r[('tren', True)][0]:+.3f} (n{r[('tren', True)][1]}) luar {r[('tren', False)][0]:+.3f} (n{r[('tren', False)][1]}) selisih {dt_:+.3f}")
    ok = all(hasil[(jn, p)][0] > 0 and hasil[(jn, p)][0] > hasil[(jn, p)][1] for p in ("2005-14", "2015-21", "2022-26"))
    print(f"{jn}: syarat lanjut WF {'TERPENUHI' if ok else 'TIDAK terpenuhi'}")
