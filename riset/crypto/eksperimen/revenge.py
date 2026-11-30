"""REVENGE / SUSULAN + aturan struktural T7 untuk mesin asli crypto swing (sesi 1 Des 2026; ATURAN_BERSAMA J, MILESTONE T7/T10).
Dipasang dengan MENAMBAL sementara method signal_bot.Engine (close / step_fill_exit / step_check), jadi berlaku untuk replay daftar
tetap (tahap0_semua_tahun.run_replay) DAN walk-forward sesuai masanya (_wf.run). Lepas dengan lepas().

REVENGE (posisi berikutnya setelah posisi UTAMA kena SL penuh, R <= -0,9; opsi juga setelah cut-loss stagnan):
  - arah 'balik' (berlawanan dengan posisi yang kena SL) atau 'searah' (masuk lagi setelah tersapu).
  - entry = STOP di level SKILL SNR (tahap 1 crypto: level PERIODE lebih sering DITEMBUS daripada level acak):
      PDL/PDH = low/high hari UTC sebelumnya · PWL/PWH = low/high minggu (Senin UTC) sebelumnya ·
      L72/H72 = low/high 72 candle (PEMBANDING non-SNR, agar terlihat apakah level SNR menambah nilai).
    Order hanya dibuat bila harga BELUM melewati level (tidak ada entry di harga yang sudah lewat, ATURAN G.4).
  - SL = k x ATR(14) dari entry; pengelolaan sama dengan posisi utama (TP 25%@1R, trailing 72 candle, cut-loss stagnan).
  - jendela W hari sejak SL; selama jendela, order revenge menggantikan order normal koin itu bila bisa dibuat
    (bila tidak bisa dibuat → mesin normal). SELL revenge ikut filter funding > 0 (opsi fund=False).
  - memakai slot biasa (maks 10) dan tidak memicu revenge lagi (tanpa berantai).
T7 STRUKTURAL:
  - searah_maks = N: order baru ditolak bila posisi+order searah (koin lain) sudah >= N.
  - jeda_koin = X hari: setelah SL penuh di satu koin, koin itu tidak membuat order baru selama X hari (tanpa revenge).
Anti-optimis: SL dicek dulu (mesin asli), fill di max(entry, open), SL di candle fill dihitung (mesin asli), biaya REAL dari add_costs.
"""
import numpy as np

sb = None
CFG = None
REVSET = set()
_ASLI = None
_LV = {}


def _levels(coin, D):
    key = (coin, len(D["T"]))
    if key in _LV: return _LV[key]
    T = np.asarray(D["T"], np.int64); H = np.asarray(D["H"], float); L = np.asarray(D["L"], float)
    out = {}
    for nm, gid in (("D", T // 86400), ("W", (T // 86400 + 3) // 7)):
        u, inv = np.unique(gid, return_inverse=True)
        hi = np.full(len(u), -np.inf); lo = np.full(len(u), np.inf)
        np.maximum.at(hi, inv, H); np.minimum.at(lo, inv, L)
        ph = np.concatenate([[np.nan], hi[:-1]]); pl = np.concatenate([[np.nan], lo[:-1]])
        out["P" + nm + "H"] = ph[inv]; out["P" + nm + "L"] = pl[inv]
    _LV[key] = out
    return out


def level(coin, D, i, d, jenis):
    if jenis in ("L72", "H72"):
        return (max(D["H"][i - 71:i + 1]) if d == 1 else min(D["L"][i - 71:i + 1]))
    lv = _levels(coin, D)
    k = {"PD": ("PDH", "PDL"), "PW": ("PWH", "PWL")}[jenis[:2]]
    v = lv[k[0] if d == 1 else k[1]][i]
    return None if np.isnan(v) else float(v)


def _arah_trend(D, i):
    C, EF, ES = D["C"][i], D["EF"][i], D["ES"][i]
    return 1 if (C > ES and EF > ES) else -1 if (C < ES and EF < ES) else 0


def pasang(sb_mod, cfg):
    """cfg: dict(rev=None|dict(arah='balik'|'searah', lvl='PD'|'PW'|'72', k=8, W=3, fund=True, stag=False),
                 searah_maks=None|N, jeda_koin=None|hari)."""
    global sb, CFG, _ASLI
    sb = sb_mod; CFG = cfg; REVSET.clear()
    if _ASLI is None:
        _ASLI = (sb.Engine.close, sb.Engine.step_fill_exit, sb.Engine.step_check)
    o_close, o_fe, o_ck = _ASLI
    rv = cfg.get("rev")

    def close(self, coin, ex, T, why):
        cs = self.s["coins"][coin]; p = cs["pos"]
        R = sb.blended_R(p, ex); d = p[0]
        is_rev = bool(sb.pos_ext(p).get("rev")) or (bool(cs.get("rev_pend")) and p[3] == T)
        if is_rev: REVSET.add((coin, int(p[3])))
        o_close(self, coin, ex, T, why)
        if R <= -0.9 and cfg.get("jeda_koin"):
            cs["jeda"] = T + cfg["jeda_koin"] * 86400
        if rv and not is_rev and (R <= -0.9 or (rv.get("stag") and "stagnan" in why)):
            cs["rev"] = dict(d=(-d if rv["arah"] == "balik" else d), until=T + rv["W"] * 86400)

    def fe(self, coin, i, D):
        cs = self.s["coins"].setdefault(coin, {"pend": None, "pos": None})
        had = cs.get("pend") is not None and cs.get("pos") is None
        was_rev = bool(cs.get("rev_pend"))
        o_fe(self, coin, i, D)
        if had and cs.get("pend") is None:
            p = cs.get("pos"); T = D["T"][i]
            filled = (p is not None and p[3] == T) or (p is None and self.trades and self.trades[-1][0] == coin and self.trades[-1][3] == T)
            if filled:
                cs["rev"] = None
                if was_rev:
                    REVSET.add((coin, int(T)))
                    if p is not None:
                        while len(p) < 5: p.append(abs(p[1] - p[2]))
                        if len(p) == 5: p.append({"rev": True})
                        else: p[5]["rev"] = True
            cs["rev_pend"] = False

    def ck(self, coin, i, D, allow):
        cs = self.s["coins"].setdefault(coin, {"pend": None, "pos": None})
        if cs.get("pos") is not None:
            return o_ck(self, coin, i, D, allow)
        T = D["T"][i]
        if cfg.get("jeda_koin") and T < cs.get("jeda", 0):
            if cs.get("pend"): self.notify("cancel", coin, reason="jeda koin setelah SL")
            cs["pend"] = None; cs["rev_pend"] = False
            return
        r = cs.get("rev")
        if rv and r:
            if T > r["until"]:
                cs["rev"] = None
            else:
                d = r["d"]; jen = rv["lvl"] if rv["lvl"] != "72" else ("H72" if d == 1 else "L72")
                lv = level(coin, D, i, d, jen)
                ok = lv is not None and (D["C"][i] - lv) * d < 0
                if ok and d == -1 and rv.get("fund", True):
                    f = self.funding_fn(coin, T); ok = f is not None and f > 0
                old = cs.get("pend")
                if ok and allow(coin, old):
                    new = [d, lv, lv - d * rv["k"] * D["A"][i]]
                    if not old or abs(new[1] - old[1]) > 1e-12 or new[0] != old[0]:
                        self.notify("order", coin, d=new[0], entry=new[1], sl=new[2], t=T, replace=bool(old), old=old, price=D["C"][i])
                    cs["pend"] = new; cs["rev_pend"] = True
                    return
        cs["rev_pend"] = False
        n = cfg.get("searah_maks")
        if n:
            d = _arah_trend(D, i)
            if d:
                m = sum(1 for c2, s2 in self.s["coins"].items() if c2 != coin and (
                    (s2.get("pos") and s2["pos"][0] == d) or (s2.get("pend") and s2["pend"][0] == d)))
                if m >= n:
                    a0 = allow; allow = lambda c, old: False
        return o_ck(self, coin, i, D, allow)

    sb.Engine.close, sb.Engine.step_fill_exit, sb.Engine.step_check = close, fe, ck


def lepas():
    global CFG
    if _ASLI is not None:
        sb.Engine.close, sb.Engine.step_fill_exit, sb.Engine.step_check = _ASLI
    CFG = None


def tandai(df):
    """Kolom rev = trade revenge (dari REVSET)."""
    df = df.copy()
    df["rev"] = [(c, int(t)) in REVSET for c, t in zip(df.coin, df.t_fill)]
    return df


def runtun(v):
    best = cur = 0
    for x in v:
        cur = cur + 1 if x < 0 else 0; best = max(best, cur)
    return best
