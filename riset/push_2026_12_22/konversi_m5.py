"""HistData M1 bid -> M5 UTC npz. Zona waktu file (diperiksa per hari vs Dukascopy H1): s.d. 2018 = New York (DST AS),
2019+ = UTC-5 dengan DST Eropa. BUKAN EST tetap seperti tertulis di dokumentasinya. Pemakaian: konversi_m5.py <folder csv> <folder npz> PAIR..."""
import sys, glob, os, numpy as np, pandas as pd
src, dst = sys.argv[1:3]
for p in sys.argv[3:]:
    L = []
    for f in sorted(glob.glob(f"{src}/{p}_*.csv")):
        d = pd.read_csv(f, sep=";", header=None, names=["t", "o", "h", "l", "c", "v"], dtype={"t": str})
        L.append(d)
    d = pd.concat(L); t = pd.to_datetime(d.t, format="%Y%m%d %H%M%S")
    loc = t.values.astype("datetime64[s]").astype(np.int64); u = loc + 5 * 3600      # tebakan awal UTC
    z = pd.to_datetime(u, unit="s", utc=True); yl = pd.to_datetime(loc, unit="s").year
    ny = u - z.tz_convert("America/New_York").tz_localize(None).astype("datetime64[s]").astype(np.int64)
    ld = z.tz_convert("Europe/London").tz_localize(None).astype("datetime64[s]").astype(np.int64) - u
    musim = np.where(yl <= 2018, ny == 4 * 3600, ld == 3600)
    d["t"] = u - 3600 * musim; d = d.drop_duplicates("t").sort_values("t"); d["b"] = d.t // 300 * 300
    g = d.groupby("b").agg(o=("o", "first"), h=("h", "max"), l=("l", "min"), c=("c", "last"), n=("c", "size"))
    np.savez_compressed(f"{dst}/{p}.npz", t=g.index.values, o=g.o.values, h=g.h.values, l=g.l.values, c=g.c.values, n=g.n.values)
    print(p, len(d), len(g), pd.to_datetime(g.index[0], unit="s"), pd.to_datetime(g.index[-1], unit="s"), flush=True)
