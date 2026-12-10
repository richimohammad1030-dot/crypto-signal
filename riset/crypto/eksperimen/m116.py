"""#116 MODE RUNTUN di dalam mesin asli (sesi 11 Des 2026; pra-daftar m116_pradaftar_2026-12-11.md).
Dipasang SESUDAH k4.pasang (membungkus Engine.step_fill_exit / close milik K4).
cfg = None | ('fill', S) | ('all', S). TP mode runtun = 67% @ +0,4R (#91, 27 Nov; tidak di-tuning).
MSET berisi (koin, t_fill) posisi yang memakai TP mode runtun (mode 'fill': ditandai saat terisi; 'all': saat TP diubah)."""
FRAC_M, R_M = 0.67, 0.4
MSET = set()
_sb = None
_ASLI = None


def pasang(sb, cfg):
    global _sb, _ASLI
    _sb = sb
    MSET.clear()
    if not cfg:
        _ASLI = None
        return
    mode, thr = cfg
    _ASLI = (sb.Engine.step_fill_exit, sb.Engine.close)
    FE1, CL1 = _ASLI

    def fe(self, coin, i, D):
        cs = self.s["coins"].setdefault(coin, {"pend": None, "pos": None})
        S = self.s.get("s116", 0)
        p = cs.get("pos"); T = D["T"][i]
        pakai = False
        if p is not None and p[3] < T and not sb.pos_ext(p).get("part"):
            if mode == "fill":
                pakai = (coin, int(p[3])) in MSET
            elif S >= thr:
                pakai = True; MSET.add((coin, int(p[3])))
        if pakai:
            r0, f0 = sb.TP1_R, sb.TP1_FRAC
            sb.TP1_R, sb.TP1_FRAC = R_M, FRAC_M
            try:
                FE1(self, coin, i, D)
            finally:
                sb.TP1_R, sb.TP1_FRAC = r0, f0
            return
        had = p is None and cs.get("pend") is not None
        FE1(self, coin, i, D)
        p2 = cs.get("pos")
        if mode == "fill" and had and p2 is not None and p2[3] == T and S >= thr:
            MSET.add((coin, int(T)))

    def close(self, coin, ex, T, why):
        p = self.s["coins"][coin]["pos"]
        virt = bool(sb.pos_ext(p).get("virt"))
        R = sb.blended_R(p, ex)
        CL1(self, coin, ex, T, why)
        if not virt:
            if R < 0: self.s["s116"] = self.s.get("s116", 0) + 1
            elif R > 0: self.s["s116"] = 0

    sb.Engine.step_fill_exit, sb.Engine.close = fe, close


def lepas():
    global _ASLI
    if _ASLI is not None:
        _sb.Engine.step_fill_exit, _sb.Engine.close = _ASLI
        _ASLI = None


def tandai(df):
    df = df.copy()
    df["m116"] = [(c, int(t)) in MSET for c, t in zip(df.coin, df.t_fill)]
    return df
