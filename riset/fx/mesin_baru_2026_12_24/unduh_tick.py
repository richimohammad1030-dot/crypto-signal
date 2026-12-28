"""Tick HistData -> hitungan per M5 UTC: n, naik, turun, mid terakhir. python unduh_tick.py <tahun0> <tahun1> [PAIR,..] -> $FXD/tick/PAIR_YYYYMM.npz (berkas mentah tidak disimpan)"""
import sys, re, io, os, time, zipfile, urllib.request, urllib.parse, numpy as np, pandas as pd
from concurrent.futures import ProcessPoolExecutor
FXD = os.environ.get("FXD", os.path.expanduser("~/fxd")); UA = {"User-Agent": "Mozilla/5.0"}; os.makedirs(f"{FXD}/tick", exist_ok=True)
MAYOR = ["EURUSD", "GBPUSD", "USDJPY", "AUDUSD", "USDCAD", "USDCHF", "NZDUSD"]
def ke_utc(loc):
    """detik lokal HistData -> UTC; aturan sama dengan konversi_m5.py"""
    h, k = np.unique(loc // 3600, return_inverse=True); u = h * 3600 + 5 * 3600; z = pd.to_datetime(u, unit="s", utc=True); yl = pd.to_datetime(h * 3600, unit="s").year
    s = lambda tz: z.tz_convert(tz).tz_localize(None).values.astype("datetime64[s]").astype(np.int64)
    return loc + 5 * 3600 - 3600 * np.where(yl <= 2018, u - s("America/New_York") == 4 * 3600, s("Europe/London") - u == 3600)[k]
def hitung(t, mid):
    """t detik UTC urut, mid -> per M5"""
    b = t // 300 * 300; d = np.r_[0, np.sign(np.diff(np.round(mid, 7)))]; d[np.r_[False, np.diff(t) > 3600]] = 0
    u, a = np.unique(b, return_index=True); return dict(t=u, n=np.add.reduceat(np.ones(len(b)), a).astype(np.int32), up=np.add.reduceat((d > 0) * 1, a).astype(np.int32), dn=np.add.reduceat((d < 0) * 1, a).astype(np.int32), c=mid[np.r_[a[1:], len(b)] - 1])
def satu(x):
    p, y, m = x; fn = f"{FXD}/tick/{p}_{y}{m:02d}.npz"
    if os.path.exists(fn): return
    u = f"https://www.histdata.com/download-free-forex-historical-data/?/ascii/tick-data-quotes/{p.lower()}/{y}/{m}"; er = ""
    for k in range(3):
        try:
            h = urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60).read().decode("utf8", "ignore")
            d = {k: (re.search(rf'id="{k}" value="([^"]*)"', h) or [0, ""])[1] for k in ("tk", "date", "datemonth", "platform", "timeframe", "fxpair")}
            if not d["tk"]: return f"{p} {y}{m:02d} kosong"
            r = urllib.request.urlopen(urllib.request.Request("https://www.histdata.com/get.php", data=urllib.parse.urlencode(d).encode(), headers={**UA, "Referer": u}), timeout=180).read()
            z = zipfile.ZipFile(io.BytesIO(r)); q = pd.read_csv(z.open([n for n in z.namelist() if n.endswith(".csv")][0]), header=None, usecols=[0, 1, 2], names=["t", "a", "b"], dtype={"t": str})
            s = q.t.str; v = pd.to_datetime(s[:8], format="%Y%m%d").values.astype("datetime64[s]").astype(np.int64) + s[9:11].astype(int).values * 3600 + s[11:13].astype(int).values * 60 + s[13:15].astype(int).values
            v = ke_utc(v); o = np.argsort(v, kind="stable"); np.savez_compressed(fn, **hitung(v[o], ((q.a + q.b) / 2).values[o])); return
        except Exception as e: er = str(e)[:80]; time.sleep(3)
    return f"{p} {y}{m:02d} ERR {er}"
if __name__ == "__main__":
    a, b = int(sys.argv[1]), int(sys.argv[2]); L = [(p, y, m) for y in range(a, b + 1) for m in range(1, 13) for p in (sys.argv[3].split(",") if len(sys.argv) > 3 else MAYOR)]
    with ProcessPoolExecutor(5) as ex: G = [g for g in ex.map(satu, L) if g]
    print(len(L) - len(G), "ok ·", len(G), "gagal", G[:15]); print("SELESAI")
