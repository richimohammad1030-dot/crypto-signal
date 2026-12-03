"""Validasi M5 (ATURAN G.1) kandidat WF-2 t7_keluar_fx (3 Des 2026): parameter TETAP (tanpa pemilihan ulang).
Mesin juara dijalankan ulang di data M5 Dukascopy 2020-2026 (4 pair: EURUSD GBPUSD USDJPY AUDUSD) — isi/keluar & jalur lapisan
di candle M5 — dibandingkan dengan H1 pada 4 pair & periode yang sama."""
import os, sys, calendar
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import t7_keluar_fx as T
import backtest as B, fx as BANK, keluarga_usulan as KU, inti, signifikansi as SG

PAIR4 = ["EURUSD", "GBPUSD", "USDJPY", "AUDUSD"]
KAND = dict(b=0.75, k=0.4, p=1.5, f=0.5)


def kandidat(data):
    M = BANK.Mesin(data); KU._C.clear(); FE = KU._fitur(M)
    base = T.mentah(data); jal = T.pembuat_jalur(data)
    keep = {(x["pair"], x["t0"], x["strat"]) for x in KU._wf(base, FE, ("SUS",), "rng5", 0.8, 0.0, "atas", None)}
    tr = [x for x in T.lapis(base, jal, **KAND) if (x["pair"], x["t0"], x["strat"]) in keep]
    return base, inti.monitor_pf(tr, 365, 1.0, 0.5, 20, "pair")


if __name__ == "__main__":
    import fx_live as FL
    FL_PAIRS = FL.PAIRS
    h1 = [B.load(p) for p in PAIR4]
    os.environ["FX_DATA"] = "data_m5/{pair}_m5_*.json.gz"; m5 = [B.load(p) for p in PAIR4]
    a = "2020-02-01"         # beri ruang pemanasan indikator D1 di data M5 (mulai 2020)
    t0 = calendar.timegm((2020, 2, 1, 0, 0, 0))
    for lbl, data in (("H1 4 pair", h1), ("M5 4 pair", m5)):
        jr, kd = kandidat(data)
        for nm, tr, s in (("juara", jr, 0), ("kandidat", kd, 0), ("juara stres", jr, BANK.STRES), ("kandidat stres", kd, BANK.STRES)):
            v = inti.nilai([dict(x, r=x["r"] - s) for x in tr], FL.RISK_PCT, a, None, 0)
            print(f"{lbl:<10} {nm:<15} n{v['n']} WR {v['wr']*100:.0f}% PF {v['pf']:.2f} R/thn {v['rthn']:+.1f} DD {v['ddR']:.1f}R runtun {v['beruntun']} minus {v['minus']}")
        for s in (0, BANK.STRES):
            g = SG.banding([(x["t1"], x["r"] - s) for x in jr], [(x["t1"], x["r"] - s) for x in kd], t0, None)
            print(f"{lbl} P_rasio kandidat vs juara (stres {s}): {g['P_rasio_lebih_baik']} P_R {g['P_R_lebih_baik']}")
