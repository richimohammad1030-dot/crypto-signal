"""Push 18 Des 2026 · aturan risiko EX-ANTE R-WF17 untuk K4 (pra-daftar push_2026_12_18_pradaftar.md).
Argumen: <csv K4 bot> <csv K4 pit> <folder data>
Kurva MTM per jam = logika m117_mtm.py (R tertutup + R mengambang posisi terbuka, stres −0,03R saat tutup), mulai 2020-01-01.
risiko(Y) = min(0,85, 17 / max(DD_R MTM stres bot, PIT) pada 2020-01-01 .. akhir Y−1)."""
import json, sys
import numpy as np, pandas as pd
CSV_BOT, CSV_PIT, DATA = sys.argv[1:4]
FRAC, STRES, CAP, TGT = 0.25, 0.03, 0.85, 17.0
TZ = "Asia/Jakarta"
T0 = int(pd.Timestamp("2020-01-01", tz=TZ).timestamp())
yts = lambda y: int(pd.Timestamp(f"{y}-01-01", tz=TZ).timestamp())


def siapkan(csv):
    df = pd.read_csv(csv); df = df[~df.virt.astype(bool)].copy()
    df = df[df.t_exit >= T0].sort_values("t_exit")
    t_all = np.arange(T0 // 3600 * 3600, int(df.t_exit.max()) + 3600, 3600, dtype=np.int64)
    fl = np.zeros(len(t_all)); cl = np.zeros(len(t_all)); ncl = np.zeros(len(t_all))
    kl = {}
    for x in df.itertuples():
        i = min(np.searchsorted(t_all, x.t_exit), len(t_all) - 1)
        cl[i] += x.R_REAL; ncl[i] += 1
        if x.coin not in kl:
            rows = json.load(open(f"{DATA}/klines/{x.coin}.json"))
            kl[x.coin] = (np.array([r[0] for r in rows], dtype=np.int64), np.array([r[4] for r in rows], dtype=float))
        T, C = kl[x.coin]
        a, b = np.searchsorted(T, max(x.t_fill, t_all[0])), np.searchsorted(T, x.t_exit)
        if b <= a: continue
        tt, cc = T[a:b], C[a:b]
        f = x.d * (cc - x.e) / x.r0
        if not (isinstance(x.t_part, float) and np.isnan(x.t_part)):
            f = np.where(tt >= x.t_part, (1 - FRAC) * f + FRAC * x.d * (x.px_part - x.e) / x.r0, f)
        ii = np.searchsorted(t_all, tt); ok = (ii < len(t_all)) & (t_all[np.minimum(ii, len(t_all) - 1)] == tt)
        np.add.at(fl, ii[ok], f[ok])
    return dict(t=t_all, fl=fl, cl=cl, ncl=ncl, df=df)


def ddR(v):
    return float(np.max(np.maximum.accumulate(np.concatenate([[0.0], v]))[1:] - v)) if len(v) else 0.0


def kurvaR(U, stres, t1=None):
    m = np.ones(len(U["t"]), bool) if t1 is None else U["t"] < t1
    return np.cumsum((U["cl"] - stres * U["ncl"])[m]) + U["fl"][m]


def ekuitas(U, risk_fn, stres, a, b):
    """risk_fn(tahun) -> risiko %; kurva MTM % pada [a,b) (majemuk & tanpa majemuk), mulai 1 di a."""
    t = U["t"]; m = (t >= a) & (t < b); tt = t[m]
    yrs = pd.to_datetime(tt, unit="s", utc=True).tz_convert(TZ).year.values
    rk = np.array([risk_fn(y) for y in yrs]) / 100
    r = (U["cl"] - stres * U["ncl"])[m]
    e_cl = np.cumprod(1 + rk * r)
    eq = e_cl * (1 + rk * U["fl"][m])
    lin = np.cumsum(rk * r) + rk * U["fl"][m]
    dd = float(np.max(1 - eq / np.maximum.accumulate(np.concatenate([[1.0], eq]))[1:])) * 100
    ddl = float(np.max(np.maximum.accumulate(np.concatenate([[0.0], lin]))[1:] - lin)) * 100
    th = (b - a) / (365.25 * 86400) if b < t[-1] else (t[-1] - a) / (365.25 * 86400)
    return dd, ddl, float(np.sum(rk * r)) * 100 / th


U = {"bot": siapkan(CSV_BOT), "pit": siapkan(CSV_PIT)}
print("#### push 18 Des · R-WF17 · posisi", {k: len(v["df"]) for k, v in U.items()})
print("DD MTM stres (R, tanpa majemuk) per jendela latih 2020-01-01 .. akhir Y-1:")
RISK = {}
for Y in range(2022, 2028):
    d = {k: ddR(kurvaR(v, STRES, yts(Y))) for k, v in U.items()}
    RISK[Y] = min(CAP, TGT / max(d.values()))
    print(f"  latih s.d. {Y-1}: bot {d['bot']:5.1f}R · PIT {d['pit']:5.1f}R → risiko {Y}: {RISK[Y]:.3f}%")
d_all = {k: ddR(kurvaR(v, STRES)) for k, v in U.items()}
usul = min(CAP, TGT / max(d_all.values()))
print(f"  latih s.d. 17 Des 2026 (semua data): bot {d_all['bot']:.1f}R · PIT {d_all['pit']:.1f}R → RISIKO USULAN {usul:.3f}%")

a, b = yts(2022), yts(2027)
print("\nWF jahit OOS 2022-2026 (risiko per tahun dari aturan):")
for k, v in U.items():
    for s in (0.0, STRES):
        dd, ddl, pth = ekuitas(v, lambda y: RISK[y], s, a, b)
        print(f"  {k:3s} {'stres ' if s else 'nominal'}: DD MTM {dd:5.1f}% (tanpa majemuk {ddl:5.1f}%) · {pth:+5.1f}%/thn  "
              f"{'T6 ✅' if dd <= 20 else 'T6 ❌'} {'T5 ✅' if pth >= 10 else 'T5 ❌'}")
    for Y in range(2022, 2027):
        dd, ddl, pth = ekuitas(v, lambda y: RISK[y], STRES, yts(Y), yts(Y + 1))
        print(f"      {Y} stres @{RISK[Y]:.2f}%: DD MTM dalam-tahun {dd:4.1f}% · {pth:+5.1f}%")
print(f"\nRisiko usulan tetap {usul:.3f}% pada 2022-26 (konfirmasi, latih ⊃ uji):")
for rr in (usul, 0.85):
    for k, v in U.items():
        for s in (0.0, STRES):
            dd, ddl, pth = ekuitas(v, lambda y: rr, s, a, b)
            print(f"  @{rr:.2f}% {k:3s} {'stres ' if s else 'nominal'}: DD MTM {dd:5.1f}% (tanpa majemuk {ddl:5.1f}%) · {pth:+5.1f}%/thn")
json.dump(dict(risiko_tahun=RISK, usul=usul, dd_latih_semua=d_all), open("/tmp/push18_risiko.json", "w"), indent=1)
