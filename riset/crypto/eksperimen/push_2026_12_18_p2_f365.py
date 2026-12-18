"""Putaran 2 · filter F365 (pra-daftar push_2026_12_18_p2_pradaftar.md): koin tanpa posisi dengan umur listing Binance USDT < 365 hari
tidak boleh membuka order baru. Pembungkus m117_mesin_2026-12-15.py (argumen sama) + env LISTING=<json dari p2_listing.py>."""
import json, os, runpy, sys
EX = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, EX)
LST = {c: v["t"] for c, v in json.load(open(os.environ["LISTING"])).items() if v.get("t")}
HARI = 365 * 86400
import k4
_pasang = k4.pasang
def pasang(sb, cfg):
    _pasang(sb, cfg)
    asli = sb.Engine.step_check
    def ck(self, coin, i, D, allow_new):
        cs = self.s["coins"].setdefault(coin, {"pend": None, "pos": None})
        if cs.get("pos") is None and coin in LST and D["T"][i] - LST[coin] < HARI:
            cs["pend"] = None
            return
        return asli(self, coin, i, D, allow_new)
    sb.Engine.step_check = ck
k4.pasang = pasang
runpy.run_path(os.path.join(EX, "m117_mesin_2026-12-15.py"), run_name="__main__")
