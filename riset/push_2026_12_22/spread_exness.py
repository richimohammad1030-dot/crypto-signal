"""Spread ASLI akun Standard Cent dari arsip tick publik Exness (ticks.ex2archive.com). Keluaran: spread rata2 & p90 per 5 menit-dalam-hari (UTC) per bulan sampel."""
import sys, io, os, zipfile, urllib.request, numpy as np, pandas as pd
from concurrent.futures import ProcessPoolExecutor
D = "/home/claude/ext/spr"
def satu(a):
    p, y, m = a; f = f"{D}/{p}_{y}_{m:02d}.npz"
    if os.path.exists(f): return f"{p} {y}-{m} ada"
    try: b = urllib.request.urlopen(urllib.request.Request(f"https://ticks.ex2archive.com/ticks/{p}/{y}/{m:02d}/Exness_{p}_{y}_{m:02d}.zip", headers={"User-Agent": "Mozilla/5.0"}), timeout=280).read()
    except Exception as e: return f"{p} {y}-{m} GAGAL {str(e)[:60]}"
    z = zipfile.ZipFile(io.BytesIO(b)); d = pd.read_csv(z.open(z.namelist()[0]), usecols=[2, 3, 4], names=["t", "b", "a"], header=0, engine="c"); s = (d.a - d.b).values; t = d.t.str.slice(0, 16); k = pd.factorize(t); u = pd.to_datetime(k[1], utc=True, format="mixed"); mnt = (u.hour * 60 + u.minute).values; hr = u.dayofweek.values
    g = pd.DataFrame(dict(k=k[0], s=s, b=d.b.values)).groupby("k"); q = pd.DataFrame(dict(m=mnt // 5, d=hr, s=g.s.mean().values, b=g.b.first().values)); q = q[q.d < 5]; h = q.groupby("m").s
    np.savez_compressed(f, m=h.mean().index.values, rata=h.mean().values, med=h.median().values, p90=h.quantile(.9).values, px=q.b.median(), n=len(d)); return f"{p} {y}-{m} ok {len(b) >> 20}MB tick {len(d)} spread med {np.median(q.s):.5f}"
if __name__ == "__main__":
    J = [(p, y, m) for p in sys.argv[1].split(",") for y in range(int(sys.argv[2]), int(sys.argv[3]) + 1) for m in map(int, sys.argv[4].split(","))]
    with ProcessPoolExecutor(2) as E:
        for r in E.map(satu, J): print(r, flush=True)
