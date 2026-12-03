"""K4 · manajemen keluar T7 + jeda beruntun DI DALAM mesin asli crypto swing (live-konsisten; sesi 4 Des 2026).
Dipasang di atas revenge.pasang (K2) dengan menambal Engine.step_fill_exit / close / step_check. Lihat k4_mesin_2026-12-04.py
untuk definisi lengkap. cfg = dict(b, k, frac, lock_at='cek'|'h1', jeda=None|('bay', N, 0)|('jam', N, H)).
Pemakaian:  import revenge as RV, k4
            RV.pasang(sb, dict(rev=dict(arah="searah", lvl="72", k=8, W=3)));  k4.pasang(sb, cfg)  ...  k4.lepas(); RV.lepas()
Setelah replay: k4.LOCKX / k4.VIRT berisi (koin, t_fill) trade yang keluar di kunci / trade bayangan (bukan trade nyata)."""
CFG = {}
LOCKX, VIRT = set(), set()
_sb = None
_ASLI = None
_TP1 = None


def _ext(p):
    while len(p) < 5: p.append(abs(p[1] - p[2]))
    if len(p) == 5: p.append({})
    return p[5]


def _lock(p):
    d, e = p[0], p[1]; r0 = _sb.pos_r0(p); x = _ext(p)
    if x.get("mfe", 0) >= CFG["b"]:
        lk = e + d * CFG["k"] * r0
        if (d == 1 and lk > p[2]) or (d == -1 and lk < p[2]):
            p[2] = lk; x["lock"] = lk


def pasang(sb, cfg):
    global _sb, _ASLI, _TP1
    _sb = sb
    _ASLI = (sb.Engine.step_fill_exit, sb.Engine.close, sb.Engine.step_check)
    _TP1 = sb.TP1_FRAC
    FE0, CL0, CK0 = _ASLI
    CFG.clear(); CFG.update(cfg); LOCKX.clear(); VIRT.clear()
    sb.TP1_FRAC = cfg["frac"]

    def fe(self, coin, i, D):
        cs = self.s["coins"].setdefault(coin, {"pend": None, "pos": None})
        had = cs.get("pend") is not None and cs.get("pos") is None
        vpend = bool(cs.get("vpend"))
        FE0(self, coin, i, D)
        p = cs.get("pos"); T = D["T"][i]
        if had and cs.get("pend") is None:
            if vpend and p is not None and p[3] == T:
                _ext(p)["virt"] = True
            cs["vpend"] = False
        if p is not None and p[3] < T and CFG["b"]:
            d, e = p[0], p[1]; r0 = sb.pos_r0(p); x = _ext(p)
            fav = (D["H"][i] - e) / r0 if d == 1 else (e - D["L"][i]) / r0
            x["mfe"] = max(x.get("mfe", 0.0), fav)
            if CFG["lock_at"] == "h1":
                _lock(p)

    def close(self, coin, ex, T, why):
        cs = self.s["coins"][coin]; p = cs["pos"]; x = sb.pos_ext(p)
        virt = bool(x.get("virt")); R = sb.blended_R(p, ex)
        if x.get("lock") is not None and why == "kena SL" and abs(p[2] - x["lock"]) < 1e-12:
            LOCKX.add((coin, int(p[3])))
        if virt: VIRT.add((coin, int(p[3])))
        CL0(self, coin, ex, T, why)
        j = CFG["jeda"]
        if virt:
            cs["rev"] = None                                     # posisi bayangan tidak memicu revenge
            if j and j[0] == "bay" and self.s.get("pause") and R > 0:
                self.s["pause"] = False; self.s["streak"] = 0
            return
        if j:
            self.s["streak"] = self.s.get("streak", 0) + 1 if R < 0 else 0
            if self.s["streak"] >= j[1]:
                if j[0] == "jam": self.s["pause_until"] = T + 3600 + j[2] * 3600; self.s["streak"] = 0
                else: self.s["pause"] = True

    def ck(self, coin, i, D, allow):
        cs = self.s["coins"].setdefault(coin, {"pend": None, "pos": None})
        p = cs.get("pos")
        if p is not None:
            if CFG["b"] and CFG["lock_at"] == "cek": _lock(p)
            return CK0(self, coin, i, D, allow)
        T = D["T"][i]; j = CFG["jeda"]
        if j and j[0] == "jam" and T < self.s.get("pause_until", 0):
            if cs.get("pend"): self.notify("cancel", coin, reason="jeda beruntun")
            cs["pend"] = None; cs["rev_pend"] = False
            return
        CK0(self, coin, i, D, allow)
        if j and j[0] == "bay":
            cs["vpend"] = bool(self.s.get("pause")) and cs.get("pend") is not None

    sb.Engine.step_fill_exit, sb.Engine.close, sb.Engine.step_check = fe, close, ck


def lepas():
    if _ASLI is not None:
        _sb.Engine.step_fill_exit, _sb.Engine.close, _sb.Engine.step_check = _ASLI
        _sb.TP1_FRAC = _TP1


def tandai(df):
    df = df.copy()
    df["lock"] = [(c, int(t)) in LOCKX for c, t in zip(df.coin, df.t_fill)]
    df["virt"] = [(c, int(t)) in VIRT for c, t in zip(df.coin, df.t_fill)]
    return df
