"""Tick Exness -> M5 bid UTC (hemat memori). Pemakaian: tick_m5.py SYM[,SYM] TAHUN BLN,BLN FOLDER"""
import sys, os, zipfile, urllib.request, tempfile, numpy as np, pandas as pd
from concurrent.futures import ProcessPoolExecutor
def satu(a):
    p, y, m, D = a; f = f"{D}/{p}_{y}_{m:02d}.npz"
    if os.path.exists(f): return f"{p} {m} ada"
    fn = tempfile.mktemp(suffix=".zip")
    for k in range(3):
        try:
            r = urllib.request.urlopen(urllib.request.Request(f"https://ticks.ex2archive.com/ticks/{p}/{y}/{m:02d}/Exness_{p}_{y}_{m:02d}.zip", headers={"User-Agent": "Mozilla/5.0"}), timeout=120)
            with open(fn, "wb") as o:
                while (b := r.read(1 << 22)): o.write(b)
            break
        except Exception as e: er = str(e)
    else: return f"{p} {y}-{m} GAGAL {er[:60]}"
    z = zipfile.ZipFile(fn); L = []
    for d in pd.read_csv(z.open(z.namelist()[0]), usecols=[2, 3, 4], names=["t", "b", "a"], header=0, chunksize=700000):
        c = pd.Categorical(d.t.str.slice(0, 16)); u = pd.to_datetime(pd.Index(c.categories), utc=True, format="mixed").tz_localize(None).values.astype("datetime64[s]").astype(np.int64)
        d["k"] = u[c.codes] // 300 * 300; d["s"] = d.a - d.b; L.append(d.groupby("k").agg(o=("b", "first"), h=("b", "max"), l=("b", "min"), c=("b", "last"), n=("b", "size"), s=("s", "sum")))
    os.remove(fn); q = pd.concat(L).groupby(level=0).agg(o=("o", "first"), h=("h", "max"), l=("l", "min"), c=("c", "last"), n=("n", "sum"), s=("s", "sum")); np.savez_compressed(f, t=q.index.values, o=q.o, h=q.h, l=q.l, c=q.c, n=q.n, s=q.s / q.n); return f"{p} {y}-{m} {len(q)} candle"
if __name__ == "__main__":
    with ProcessPoolExecutor(2) as E:
        for r in E.map(satu, [(p, int(sys.argv[2]), m, sys.argv[4]) for p in sys.argv[1].split(",") for m in map(int, sys.argv[3].split(","))]): print(r, flush=True)
