"""FX 13 Des 2026 — AUDIT ATURAN H: SUSULAN live rugi 2 minggu berturut-turut (30 Nov-4 Des −0,52R · 7-11 Des −0,92R; 7 trade −1,44R).
Pertanyaan: (1) seberapa sering SUSULAN juara rugi 2 minggu beruntun di backtest (laju dasar) & apakah 7 trade −1,44R di luar rentang;
(2) aksi yang diuji: SUSULAN dilewati / setengah risiko setelah 2 minggu rugi beruntun (saklar mingguan ex-ante) — punya edge atau tidak
(IS <= 2022 memilih, OOS 2023+ menguji); (3) lapisan kandidat (#27 kunci b0,75/k0,4) pada 7 trade SUSULAN live (bayangan offline).
Jalankan: python riset/fx/eksperimen/audit_susulan_fx_2026-12-13.py"""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np
import t7_keluar_fx as T
import inti
W = __import__("wf_ansambel_fx_2026-12-06")
WIB = 7 * 3600


def minggu(t): return (t + WIB + 3 * 86400) // (7 * 86400)   # minggu Senin-Minggu WIB


def saklar(tr, w, k=2):
    """SUS minggu ini dibobot w bila SUS rugi k minggu penuh terakhir berturut-turut (minggu sebelumnya sudah selesai = ex-ante)."""
    g = {}
    for x in tr:
        if x["strat"] == "SUS": g[minggu(x["t0"])] = g.get(minggu(x["t0"]), 0) + x["r"]
    out = []
    for x in tr:
        if x["strat"] == "SUS":
            m = minggu(x["t0"]); lalu = [g.get(m - i) for i in range(1, k + 1)]
            if all(v is not None and v < 0 for v in lalu):
                if w > 0: out.append(dict(x, r=x["r"] * w))
                continue
        out.append(x)
    return out


if __name__ == "__main__":
    import fx as BANK
    data = BANK.muat(None)[0]; base = T.mentah(data); jalur = T.pembuat_jalur(data)
    sus = [x for x in base if x["strat"] == "SUS"]
    g = {}
    for x in sus: g[minggu(x["t0"])] = g.get(minggu(x["t0"]), 0) + x["r"]
    ms = sorted(g); neg2 = sum(1 for m in ms if g[m] < 0 and g.get(m - 1, 0) < 0)
    print(f"SUSULAN backtest: {len(sus)} trade, {len(ms)} minggu bertrade, minggu rugi {sum(1 for m in ms if g[m] < 0)} "
          f"({sum(1 for m in ms if g[m] < 0)/len(ms):.0%}), pasangan 2 minggu rugi beruntun {neg2} ({neg2/len(ms):.0%} minggu)")
    r = np.array([x["r"] for x in sus]); rng = np.random.default_rng(1)
    sim = np.array([rng.choice(r, 7).sum() for _ in range(20000)])
    print(f"R/trade {r.mean():+.3f} sd {r.std():.2f}; 7 trade acak: P(jumlah <= -1,44R) = {(sim <= -1.44).mean():.2f}")
    for a, b in (("2015-06-01", "2023-01-01"), ("2023-01-01", None)):
        rr = [x["r"] for x in sus if (inti.tahun(x["t0"]) < 2023) == (a < "2023")]
        print(f"  {a}..{b or 'skrg'}: SUS n {len(rr)} R/trade {np.mean(rr):+.3f}")
    print("\nAksi saklar 2-minggu-rugi (IS <=2022 memilih w, OOS 2023+ menguji):")
    for w in (1.0, 0.5, 0.0):
        tr = saklar(base, w) if w < 1 else base
        print(" ", W.ring(f"IS  w{w}", tr, "2015-06-01", "2023-01-01")[0]); print(" ", W.ring(f"OOS w{w}", tr, "2023-01-01")[0])
    # (3) bayangan offline periode live: data repo + fx_cache.json (sumber sama dengan bot live; lihat replay_cache_fx_2026-12-09)
    sys.path.insert(0, os.path.abspath(os.path.join(HERE, "..", "..", "..")))
    import json, backtest as B, fx_live as F, fx_bot
    REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
    cache = json.load(open(os.path.join(REPO, "fx_cache.json")))
    def rows(p):
        bs = {r[0]: r for r in fx_bot._repo_rows(p, int(time.time() - 400 * 86400))}
        for r in cache.get(p, []): bs[r[0]] = r
        return [bs[k] for k in sorted(bs)]
    dl = [B.Pair(p, rows(p)) for p in F.PAIRS]; bl = T.mentah(dl); jl = T.pembuat_jalur(dl)
    t30 = 1795971600  # 30 Nov 2026 00:00 WIB (awal data live andal, blocker fx-setra-lag)
    for nm, tr in (("juara", bl), ("#27 kunci b0,75/k0,4", T.lapis(bl, jl, 0.75, 0.4, None, 0.0)),
                   ("#27 + parsial 50%@1,5R", T.lapis(bl, jl, 0.75, 0.4, 1.5, 0.5))):
        for st in ("SUS", None):
            L = [x for x in tr if (st is None or x["strat"] == st) and x["t0"] >= t30]
            print(f"{st or 'SEMUA'} sejak 30 Nov 2026 ({nm}): {len(L)} trade, R {sum(x['r'] for x in L):+.2f}",
                  [(time.strftime('%d%b', time.gmtime(x['t0'] + WIB)), x['pair'], x['strat'], round(x['r'], 2)) for x in L] if st else "")
