"""Uji kesetaraan mesin bot XAU live (gold_bot.GoldV2, via backtest_xau.py) vs mesin riset v2 (riset/xau/eksperimen/mesin_v2.trades,
27 Nov 2026; sebelumnya multi_mesin.baseline; urutan candle ambigu = asumsi bot, BUY duluan). Wajib IDENTIK sebelum dipasang.
Pemakaian: python riset/replay_xau.py <repo> <xau.json> [<xau_lain.json> ...]"""
import sys, os, csv, subprocess
REPO = sys.argv[1]
sys.path.insert(0, os.path.join(REPO, "riset", "xau", "eksperimen"))
import numpy as np
import audit_mesin as m
import multi_mesin as mm, mesin_v2 as V2, json
ok = True
for src in sys.argv[2:]:
    out = "/tmp/_replay_xau.csv"
    subprocess.run([sys.executable, os.path.join(REPO, "riset", "backtest_xau.py"), REPO, src, out], check=True, capture_output=True)
    bot = list(csv.DictReader(open(out)))
    D = m.muat(src); A = np.array(m.atr(list(D[2]), list(D[3]), list(D[4]), 14)); F = m.fitur(D, A)
    tab = {int(k): v for k, v in json.load(open(os.path.join(REPO, "gold_v2.json")))["tabel"].items()}
    ref = V2.trades(D, A, F, tabel=tab)          # v2 (27 Nov 2026): acuan riset/xau/eksperimen/mesin_v2.py
    beda = sum(1 for b, r in zip(bot, ref) if int(float(b["t0"])) != int(r["t0"]) or int(b["d"]) != r["d"]
               or abs(float(b["R"]) - r["R"]) > 1e-9 or b.get("strat", r["strat"]) != r["strat"]
               or abs(float(b.get("w", 1)) - r["w"]) > 1e-9) + abs(len(bot) - len(ref))
    per = " ".join(f"{k} {sum(1 for r in ref if r['strat'] == k)}" for k in ("KOMBO", "MR", "K6", "SUS", "OCO", "REV"))
    print(f"{os.path.basename(src)}: bot {len(bot)} trade vs riset {len(ref)} ({per}) -> {'IDENTIK' if beda == 0 else f'BEDA {beda}'}")
    if beda:     # diagnosis (29 Nov 2026): trade pertama yang beda + kualitas data
        import time as _t
        g = lambda t: _t.strftime('%Y-%m-%d %H:%M', _t.gmtime(int(float(t))))
        bk = {(int(float(b["t0"])), b["strat"]) for b in bot}; rk = {(int(r["t0"]), r["strat"]) for r in ref}
        print("  hanya bot  :", [(g(k[0]), k[1]) for k in sorted(bk - rk)[:5]])
        print("  hanya riset:", [(g(k[0]), k[1]) for k in sorted(rk - bk)[:5]])
        T = D[0]; dup = len(T) - len(set(T)); tidak_urut = int((np.diff(T) <= 0).sum())
        print(f"  data: {len(T)} candle {g(T[0])} s.d. {g(T[-1])} · duplikat {dup} · tidak urut {tidak_urut} · candle datar {int(((D[1] == D[2]) & (D[2] == D[3]) & (D[3] == D[4])).sum())}")
    ok &= beda == 0
print("KESIMPULAN:", "mesin bot = riset baseline" if ok else "BEDA - jangan pasang")
sys.exit(0 if ok else 1)
