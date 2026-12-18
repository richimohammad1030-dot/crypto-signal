"""PUSH 18 Des 2026 — daftar runtun >= 9 pada pilihan kunci aktif kr2 b0,3 k0,15 bersih (wa 0,5, semua jendela; info)."""
import os, sys, pickle, datetime as dt
sys.path.insert(0, "/home/claude/crypto-signal/riset/fx/eksperimen")
import t7_keluar_fx as T, inti, fx as BANK
L = __import__("wf_lintas_fx_2026-12-09"); K = __import__("push_2026_12_18_t7aktif")
d = pickle.load(open("/tmp/fxpush/lintas.pkl", "rb")); data = BANK.muat(None)[0]; jalur = T.pembuat_jalur(data)
bk = {(x["pair"], x["t0"], x["strat"]): x for x in d["base"]}; memo = {}
uji = []
for w, (a1, b0, b1) in enumerate(d["jendela"]):
    tr = K.aktif(L.campur(d["pil"][w][0], d["pil"][w][1], 0.5), d["ukuran"][w]["A"], d["ukuran"][w]["B"], 0.5, bk, jalur, 2, 0.3, 0.15, True, memo)
    uji += [x for x in tr if b0 <= inti.tahun(x["t0"]) <= b1]
uji.sort(key=lambda z: z["t1"]); cur = 0; runs = []; st = 0
for i, x in enumerate(uji):
    if x["r"] < 0:
        cur += 1; st = i if cur == 1 else st
    else:
        if cur >= 9: runs.append((st, i - 1))
        cur = 0
import numpy as np
for a, b in runs:
    print("RUNTUN", b - a + 1)
    for x in uji[a:b + 1]:
        bx = bk[(x["pair"], x["t0"], x["strat"])]
        print("  ", dt.datetime.utcfromtimestamp(x["t0"]).strftime("%Y-%m-%d %H"), dt.datetime.utcfromtimestamp(x["t1"]).strftime("%m-%d %H"), x["pair"], x["strat"], round(float(x["r"]), 2), "base", round(float(bx["r"]), 2))
