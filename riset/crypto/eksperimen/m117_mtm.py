"""#117 DD mark-to-market K4 (pra-daftar m117_pradaftar_2026-12-15.md). Argumen: <csv m117_mesin> <folder data> [label]
Ekuitas per jam = R tertutup kumulatif (R_REAL, stres −0,03R saat tutup) + R mengambang semua posisi terbuka di close candle H1.
Mengambang = d(close−e)/r0 × (1−frac bila TP sebagian sudah terisi) + frac·d(px_part−e)/r0. Biaya posisi terbuka dihitung saat tutup."""
import json, os, sys
import numpy as np, pandas as pd
CSV, DATA = sys.argv[1:3]
LAB = sys.argv[3] if len(sys.argv) > 3 else os.path.basename(CSV)
FRAC, STRES = 0.25, 0.03
Y0 = pd.Timestamp("2022-01-01", tz="Asia/Jakarta").timestamp()

df = pd.read_csv(CSV)
df = df[~df.virt.astype(bool)]
df = df[df.t_exit >= Y0 - 40 * 86400].copy()          # posisi yang masih relevan untuk 2022-26
kl = {}
for c in sorted(set(df.coin)):
    rows = json.load(open(f"{DATA}/klines/{c}.json"))
    kl[c] = (np.array([r[0] for r in rows], dtype=np.int64), np.array([r[4] for r in rows], dtype=float))

# grid waktu per jam
t_all = np.arange(int(Y0) // 3600 * 3600, int(df.t_exit.max()) + 3600, 3600, dtype=np.int64)
idx = {t: i for i, t in enumerate(t_all)}


def kurva(stres, risk):
    fl = np.zeros(len(t_all))                         # R mengambang total per jam
    closed = np.zeros(len(t_all))                     # R tertutup yang direalisasi tepat di jam itu
    for x in df.itertuples():
        r = x.R_REAL - stres
        if x.t_exit >= t_all[0]:
            closed[idx.get(int(x.t_exit), np.searchsorted(t_all, x.t_exit))] += r
        T, C = kl[x.coin]
        a, b = np.searchsorted(T, max(x.t_fill, t_all[0])), np.searchsorted(T, x.t_exit)   # candle t_fill..t_exit-1
        if b <= a: continue
        tt, cc = T[a:b], C[a:b]
        f = x.d * (cc - x.e) / x.r0
        if isinstance(x.t_part, float) and np.isnan(x.t_part): pass
        else:
            m = tt >= x.t_part
            f = np.where(m, (1 - FRAC) * f + FRAC * x.d * (x.px_part - x.e) / x.r0, f)
        ii = np.searchsorted(t_all, tt)
        ok = (ii < len(t_all)) & (t_all[np.minimum(ii, len(t_all) - 1)] == tt)
        np.add.at(fl, ii[ok], f[ok])
    # R tertutup sebelum 2022 tidak dihitung (kurva mulai 0 di 2022, sama dengan inti.nilai pada sub 2022-26)
    cum = np.cumsum(closed)
    eqR_mtm = cum + fl
    # majemuk: ekuitas tertutup majemuk (urutan tutup) × (1 + risk·mengambang)
    cl = df[df.t_exit >= t_all[0]].sort_values("t_exit")
    e_cl = np.ones(len(t_all)); e = 1.0; j = 0
    tx = cl.t_exit.values; rr = cl.R_REAL.values - stres
    for i, t in enumerate(t_all):
        while j < len(tx) and tx[j] <= t:
            e *= 1 + risk / 100 * rr[j]; j += 1
        e_cl[i] = e
    eq_mtm = e_cl * (1 + risk / 100 * fl)
    dd = lambda v: float(np.max(1 - v / np.maximum.accumulate(np.concatenate([[1.0], v]))[1:])) * 100
    ddR = lambda v: float(np.max(np.maximum.accumulate(np.concatenate([[0.0], v]))[1:] - v))
    # pembanding: DD trade tutup (cara inti.nilai)
    e2 = np.cumprod(1 + risk / 100 * rr)
    dd_tutup = float(np.max(1 - e2 / np.maximum.accumulate(np.concatenate([[1], e2]))[1:])) * 100
    i_worst = int(np.argmax(np.maximum.accumulate(eq_mtm) - eq_mtm))
    nbuka = 0
    return dict(dd_tutup=dd_tutup, dd_mtm=dd(eq_mtm), ddR_tutup=ddR(np.cumsum(rr)), ddR_mtm=ddR(eqR_mtm), dd_mtm_tanpa_majemuk=ddR(eqR_mtm) * risk,
                fl_min=float(fl.min()), t_fl_min=pd.Timestamp(int(t_all[int(np.argmin(fl))]), unit="s").strftime("%Y-%m-%d %H:%M"),
                t_dd=pd.Timestamp(int(t_all[i_worst]), unit="s").strftime("%Y-%m-%d %H:%M"))


print(f"#### #117 DD mark-to-market · {LAB} · posisi {len(df)} (tutup ≥ 2022 − 40 hari) · jam {len(t_all)}")
for risk in (0.85, 1.0):
    for s in (0.0, STRES):
        k = kurva(s, risk)
        print(f"risiko {risk:.2f}% {'stres ' if s else 'nominal'}: DD tutup {k['dd_tutup']:5.1f}% ({k['ddR_tutup']:.1f}R) · DD MTM {k['dd_mtm']:5.1f}% "
              f"({k['ddR_mtm']:.1f}R; tanpa majemuk {k['dd_mtm_tanpa_majemuk']:.1f}%) · dasar DD MTM {k['t_dd']} UTC · mengambang terburuk {k['fl_min']:.1f}R @ {k['t_fl_min']}")
        if risk == 0.85 and s:
            r20 = 0.85 * 20 / k["dd_mtm"]
            print(f"  → risiko yang membuat DD MTM stres = 20%: ±{r20:.2f}% · vonis T6-MTM @0,85%: {'LOLOS' if k['dd_mtm'] <= 20 else 'GAGAL'}")
