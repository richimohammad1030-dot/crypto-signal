"""Push 18 Des 2026 · bedah T9 PIT (diagnostik, BUKAN seleksi): dari mana selisih R/thn OOS 2024-26 PIT vs daftar bot.
Argumen: <csv K4 bot> <csv K4 pit>"""
import sys, pandas as pd
sys.path.insert(0, "."); import signal_bot as sb
TZ = "Asia/Jakarta"; S = set(sb.COINS)
def muat(f):
    d = pd.read_csv(f); d = d[~d.virt.astype(bool)].copy()
    d["y"] = pd.to_datetime(d.t_exit, unit="s", utc=True).dt.tz_convert(TZ).dt.year; return d
B, P = muat(sys.argv[1]), muat(sys.argv[2])
def rthn(d, a, b): return d[(d.y >= a) & (d.y <= b)].R_REAL.sum() / (b - a + 1 if b < 2026 else (b - a) + 351 / 365)
for nm, d in (("bot", B), ("PIT", P)):
    print(f"{nm}: R/thn 2020-23 {rthn(d, 2020, 2023):5.1f} · OOS 24-26 {rthn(d, 2024, 2026):5.1f}")
o = P[P.y >= 2024]; ob = B[B.y >= 2024]; th = 2 + 351 / 365
for lab, m in (("koin daftar bot", o.coin.isin(S)), ("koin di luar daftar bot", ~o.coin.isin(S)), ("long", o.d > 0), ("short", o.d < 0),
               ("revenge", o.rev.astype(bool)), ("keluar kunci", o.lock.astype(bool))):
    x = o[m]; print(f"  PIT OOS {lab:24s}: n {len(x):4d} · R/thn {x.R_REAL.sum()/th:+6.1f} · R/trade {x.R_REAL.mean():+.3f}")
x = ob; print(f"  bot OOS semua               : n {len(x):4d} · R/thn {x.R_REAL.sum()/th:+6.1f} · R/trade {x.R_REAL.mean():+.3f}")
# trade yang sama (koin+waktu isi) vs beda
k = lambda d: set(zip(d.coin, d.t_fill))
sama = k(o) & k(ob)
print(f"  trade identik PIT∩bot: {len(sama)} · hanya PIT {len(k(o)-sama)} (R {o[[ (c,t) not in sama for c,t in zip(o.coin,o.t_fill)]].R_REAL.sum():+.1f}) · hanya bot {len(k(ob)-sama)} (R {ob[[ (c,t) not in sama for c,t in zip(ob.coin,ob.t_fill)]].R_REAL.sum():+.1f})")
# umur koin saat isi (hari sejak candle pertama Binance) — diagnostik untuk ide T9 berikutnya, bukan seleksi
import json, numpy as np
if len(sys.argv) > 3:
    first = {c: json.load(open(f"{sys.argv[3]}/klines/{c}.json"))[0][0] for c in set(P.coin) | set(B.coin)}
    for nm, d in (("PIT", P), ("bot", B)):
        d["umur"] = (d.t_fill - d.coin.map(first)) / 86400
        for a, b in ((2020, 2023), (2024, 2026)):
            x = d[(d.y >= a) & (d.y <= b)]
            for lab, m in (("umur < 365 h", x.umur < 365), ("umur ≥ 365 h", x.umur >= 365)):
                print(f"  {nm} {a}-{b} {lab}: n {m.sum():4d} · R {x[m].R_REAL.sum():+6.1f} · R/trade {x[m].R_REAL.mean():+.3f}")
