"""BAYANGAN HARIAN FX M4 (uji maju sejak 23 Des 2026, disetujui pemilik 22 Des). Tidak mengirim sinyal, tidak menyentuh bot live.
Harga & spread: arsip tick resmi Exness (akun Standard Cent). Bulan selesai disimpan di riset/harian/data_fx_m4 (ikut commit rutinitas harian).
Pemakaian: python riset/fx/bayangan_m4.py <repo> [folder_sementara]"""
import sys, os, io, json, time, tempfile, zipfile, urllib.request, urllib.error, calendar, numpy as np, pandas as pd
from concurrent.futures import ThreadPoolExecutor
REPO = os.path.abspath(sys.argv[1]); TMP = sys.argv[2] if len(sys.argv) > 2 else tempfile.mkdtemp(); os.makedirs(TMP, exist_ok=True); sys.path.insert(0, os.path.join(REPO, "riset", "fx", "eksperimen"))
import kandidat_fx_m4 as K
DD = os.path.join(REPO, "riset", "harian", "data_fx_m4"); MAJU = 1797984000                  # 23 Des 2026 00:00 UTC
SIM = dict(EURUSD="EURUSDc", GBPUSD="GBPUSDc", USDJPY="USDJPYc", AUDUSD="AUDUSDc", USDCAD="USDCADc", USDCHF="USDCHFc", NZDUSD="NZDUSDc", SPXUSD="US500c", NSXUSD="USTECc", GRXEUR="DE30m", UKXGBP="UK100m", JPXJPY="JP225m", AUXAUD="AUS200m"); masalah = []
def unduh(p, y, m):
    """-> dict M5 bid + spread rata-rata; None bila arsip belum ada."""
    s = SIM[p]; fn = os.path.join(TMP, f"{s}_{y}_{m:02d}.zip"); u = f"https://ticks.ex2archive.com/ticks/{s}/{y}/{m:02d}/Exness_{s}_{y}_{m:02d}.zip"
    for k in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=180) as r, open(fn, "wb") as o:
                while (b := r.read(1 << 22)): o.write(b)
            break
        except urllib.error.HTTPError as e:
            if e.code == 404: return None
            time.sleep(5 * (k + 1))
        except Exception: time.sleep(5 * (k + 1))
    else: raise RuntimeError(f"unduh {s} {y}-{m:02d} gagal")
    z = zipfile.ZipFile(fn); L = []
    for d in pd.read_csv(z.open(z.namelist()[0]), usecols=[2, 3, 4], names=["t", "b", "a"], header=0, chunksize=700000):
        c = pd.Categorical(d.t.str.slice(0, 16)); v = pd.to_datetime(pd.Index(c.categories), utc=True, format="mixed").tz_localize(None).values.astype("datetime64[s]").astype(np.int64)
        d["k"] = v[c.codes] // 300 * 300; d["s"] = d.a - d.b; L.append(d.groupby("k").agg(o=("b", "first"), h=("b", "max"), l=("b", "min"), c=("b", "last"), n=("b", "size"), s=("s", "sum")))
    z.close(); os.remove(fn); q = pd.concat(L).groupby(level=0).agg(o=("o", "first"), h=("h", "max"), l=("l", "min"), c=("c", "last"), n=("n", "sum"), s=("s", "sum"))
    return dict(t=q.index.values.astype(np.int32), **{x: q[x].values.round(6) for x in "ohlc"}, s=(q.s / q.n).values.astype(np.float32))
def data():
    g = time.gmtime(); ini = (g.tm_year, g.tm_mon); BL = [(y, m) for y in range(2026, g.tm_year + 1) for m in range(1, 13) if (2026, 12) <= (y, m) <= ini]; J = [(p, b) for p in SIM for b in BL if not os.path.exists(os.path.join(DD, f"{p}_{b[0]}_{b[1]:02d}.npz"))]; B = {}
    with ThreadPoolExecutor(2) as ex: R = list(ex.map(lambda j: (j, unduh(j[0], *j[1])), J))
    for (p, b), d in R:
        if d is None:
            if b != ini or g.tm_mday > 4: masalah.append(f"{SIM[p]} {b[0]}-{b[1]:02d} belum ada di arsip")
            continue
        B[(p, b)] = d; ak = calendar.timegm((b[0] + (b[1] == 12), b[1] % 12 + 1, 1, 0, 0, 0))       # bulan selesai & lengkap -> simpan permanen
        if b != ini and d["t"][-1] >= ak - 4 * 86400: np.savez_compressed(os.path.join(DD, f"{p}_{b[0]}_{b[1]:02d}.npz"), **d)
    D = {}
    for p in SIM:
        X = [dict(np.load(os.path.join(DD, f"{p}_bibit.npz"))), dict(np.load(os.path.join(DD, f"{p}_2026_11.npz")))] + [B[(p, b)] if (p, b) in B else dict(np.load(f)) for b in BL for f in [os.path.join(DD, f"{p}_{b[0]}_{b[1]:02d}.npz")] if (p, b) in B or os.path.exists(f)]
        D[p] = tuple(np.concatenate([x[k] for x in X]).astype(np.int64 if k == "t" else float) for k in "tohlcs")
    return D
def lubang(D):
    """hari kerja sejak uji maju yang candle-nya kurang (arsip Exness pernah bolong, mis. GBPUSD 30-31 Mar 2026)."""
    ak = min(int(v[0][-1]) for v in D.values()) // 86400; o = []
    for p in K.FX7:
        d, n = np.unique(D[p][0] // 86400, return_counts=True); n = dict(zip(d.tolist(), n.tolist())); o += [f"{p} {time.strftime('%d %b', time.gmtime(x * 86400))}" for x in range(max(MAJU // 86400, ak - 30), ak) if (x + 3) % 7 < 5 and time.strftime("%m-%d", time.gmtime(x * 86400)) not in ("12-25", "01-01") and n.get(x, 0) < 200]
    return o
TRIO0 = 1798070400                                                                       # 24 Des 2026 00:00 UTC: awal uji maju TRIO
def trio(SM, ak):
    """TRIO (24 Des 2026): hanya tiga gaya yang aturannya untung di 2001-10, 2011-18, DAN 2019-26 (SUSULAN TP 1R, gotobi beli, gotobi balik), 0,75%/trade rata,
    monitor baku: PF 365 hari gaya < 1 (min 20 trade tutup) -> 0,5x. Aturan & syarat lulus: riset/fx/mesin_baru_2026_12_24/PRADAFTAR.md. Tidak ada bobot terpilih."""
    X = sorted([x for x in SM if x["s"] in ("SUS", "K1", "K2")], key=lambda x: x["t0"]); O = []
    for x in X:
        if x["t0"] < TRIO0: continue
        h = [y["r"] for y in X if y["s"] == x["s"] and not y["buka"] and x["t0"] - 365 * 86400 <= y["t1"] <= x["t0"]]; w = .5 if len(h) >= 20 and sum(v for v in h if v > 0) < -sum(v for v in h if v < 0) else 1.0
        O.append(dict(x, w=.75 * w, persen=x["r"] * .75 * w))
    S = sorted([x for x in O if not x["buka"]], key=lambda x: x["t1"]); r = np.array([x["persen"] for x in S]); dd = float((np.maximum.accumulate(np.r_[0, np.cumsum(r)])[1:] - np.cumsum(r)).max()) if len(r) else 0
    u, g = r[r > 0].sum() if len(r) else 0, -r[r < 0].sum() if len(r) else 0
    print(f"TRIO (sejak 24 Des): {len(r)} trade · {r.sum() if len(r) else 0:+.2f}% · WR {np.mean(r > 0) if len(r) else 0:.0%} · PF {u / g if g else 0:.2f} · DD {dd:.2f}% · terbuka {sum(x['buka'] for x in O)} · syarat 30 trade & 8 minggu")
    json.dump(dict(diperbarui=int(time.time()), data_sampai=ak, trade=[{k: (round(v, 5) if isinstance(v, float) else v) for k, v in x.items() if k != "u"} for x in O]), open(os.path.join(REPO, "riset", "harian", "fx_trio.json"), "w"), indent=0)
if __name__ == "__main__":
    D = data(); ak = min(int(v[0][-1]) for v in D.values()); mula = {p: time.strftime("%d %b %H:%M", time.gmtime(int(v[0][-1]) + 25200)) for p, v in D.items()}
    if time.time() - ak > 5 * 86400: masalah.append("data terakhir lebih tua dari 5 hari: " + str(min(mula.values())))
    lb = lubang(D); masalah += ["data bolong: " + ", ".join(lb[:8])] if lb else []
    SM = K.Mesin(D).semua(); T = K.tertimbang(SM, MAJU); S = sorted([x for x in T if not x["buka"]], key=lambda x: x["t1"]); print(f"Uji maju sejak 23 Des 2026 · data s.d. {time.strftime('%d %b %Y %H:%M', time.gmtime(ak + 25200))} WIB · harga & spread akun Exness Cent")
    r = np.array([x["persen"] for x in S]); eq = np.cumsum(r) if len(r) else np.zeros(1); dd = float((np.maximum.accumulate(np.r_[0, eq])[1:] - eq).max()) if len(r) else 0; run = best = 0
    for v in r: run = run + 1 if v < 0 else 0; best = max(best, run)
    print(f"M4 : {len(r)} trade · {r.sum() if len(r) else 0:+.2f}% · WR {np.mean(r > 0) if len(r) else 0:.0%} · DD {dd:.2f}% · runtun rugi {best} · terbuka {sum(x['buka'] for x in T)}")
    h = [x for x in json.load(open(os.path.join(REPO, "fx_state.json"))).get("hist", []) if x[3] >= MAJU] if os.path.exists(os.path.join(REPO, "fx_state.json")) else []; print(f"LIVE: {len(h)} trade · {sum(x[6] for x in h) * .75:+.2f}% (0,75%/trade, catatan bot)")
    for s in K.CF["bobot"]["2027"]:
        y = [x["persen"] for x in S if x["s"] == s]
        if y: print(f"  {s:<4} {len(y):>3} trade · {sum(y):+.2f}%")
    for x in (S[-8:] + [x for x in T if x["buka"]]): print(f"  - {time.strftime('%d %b %H:%M', time.gmtime(x['t0'] + 25200))} WIB {x['s']:<4} {'BUY' if x['d'] > 0 else 'SELL'} {SIM[x['p']]} @ {x['e']:.5g} SL {x['sl']:.5g} · {'TERBUKA' if x['buka'] else 'tutup'} {x['r']:+.2f}R x {x['w']:.2f}% = {x['persen']:+.2f}%")
    json.dump(dict(diperbarui=int(time.time()), data_sampai=ak, trade=[{k: (round(v, 5) if isinstance(v, float) else v) for k, v in x.items() if k != "u"} for x in T]), open(os.path.join(REPO, "riset", "harian", "fx_m4.json"), "w"), indent=0)
    _m = K.Mesin(D); K2 = [x for g in K.CF["gotobi"] for x in _m.tr("USDJPY", K.U(pd.Timestamp(g), "UTC", 0, 55), -1, .5, K.U(pd.Timestamp(g), "UTC", 3), "K2")]     # gotobi balik (fx_k1.K2)
    trio(SM + K2, ak)
    for m in masalah: print("MASALAH DATA:", m)
