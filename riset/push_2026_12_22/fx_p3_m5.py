"""V1: SELURUH pipa P3 (LINTAS WF -> rng5 WF -> kunci aktif) dijalankan ulang di M5 nyata (HistData 7 pair, 2015 - 13 Nov 2026),
bukan pendekatan delta seperti putaran 6 18 Des. Skrip asli dipakai apa adanya; hanya sumber candle & folder cache yang diganti.
Pemakaian: fx_p3_m5.py cache | p3"""
import os, sys, runpy
os.environ["FX_DATA"] = "../../ext/m5json/{pair}.json.gz"; TMP = "/tmp/fxm5"; os.makedirs(TMP, exist_ok=True)
E = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "fx", "eksperimen")); sys.path.insert(0, E)
f = {"cache": "push_2026_12_18_cache.py", "p3": "push_2026_12_18_p2_filter.py"}[sys.argv[1]]
s = open(f"{E}/{f}").read().replace("/tmp/fxpush", TMP).replace("os.path.join(HERE, f\"hasil_push", f"os.path.join(\"{TMP}\", f\"hasil_push")
g = f"{TMP}/{f}"; open(g, "w").write(s.replace("HERE = os.path.dirname(os.path.abspath(__file__))", f"HERE = {E!r}"))
sys.argv = [g] + (["R5"] if sys.argv[1] == "p3" else []); runpy.run_path(g, run_name="__main__")
