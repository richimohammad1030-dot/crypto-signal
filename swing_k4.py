"""Mesin crypto swing K4 (live sejak 1 Jan 2027). Isinya sama dengan riset/crypto/eksperimen/revenge.py + k4.py (b 0,15 · k 0,1 · frac 0,25 · cek · tanpa jeda),
ditulis sebagai kelas tanpa variabel global. Tambahan di atas signal_bot.Engine:
  KUNCI   posisi yang sudah pernah untung >= 0,15R (candle sesudah candle isi) -> di cek 4 jam SL dipindah ke entry + 0,1R. Bila harga sudah melewati
          titik itu, posisi ditutup di harga pasar (mesin: open candle berikutnya).
  REVENGE sesudah kena SL penuh (R <= -0,9): selama 3 hari, STOP searah di high/low 72 candle, SL 8 ATR. SELL tetap butuh funding > 0. Tidak berantai.
Posisi yang dibuka SEBELUM versi ini tetap memakai aturan lama sampai tutup (tidak dikunci, tidak memicu revenge).
Kesetaraan dengan mesin riset: tes/test_versi_2027.py dan riset/PEMASANGAN_2027.md."""
import signal_bot as sb

B_KUNCI, K_KUNCI, REV_ATR, REV_HARI, REV_N = 0.15, 0.10, 8.0, 3, 72


def ext(p):
    while len(p) < 5: p.append(abs(p[1] - p[2]))
    if len(p) == 5: p.append({})
    return p[5]


class EngineK4(sb.Engine):
    def __init__(self, state, funding_fn, notify, mulai=0):
        super().__init__(state, funding_fn, notify); self.mulai = mulai

    def _baru(self, p): return p[3] >= self.mulai

    def close(self, coin, ex, T, why):
        cs = self.s["coins"][coin]; p = cs["pos"]; R = sb.blended_R(p, ex); d = p[0]
        rev = bool(sb.pos_ext(p).get("rev")) or (bool(cs.get("rev_pend")) and p[3] == T); baru = self._baru(p)
        lock = sb.pos_ext(p).get("lock")
        if lock is not None and why == "kena SL" and abs(p[2] - lock) < 1e-12: why = "untung dikunci"
        super().close(coin, ex, T, why)
        if baru and not rev and R <= -0.9: cs["rev"] = dict(d=d, until=T + REV_HARI * 86400)

    def step_fill_exit(self, coin, i, D):
        cs = self.s["coins"].setdefault(coin, {"pend": None, "pos": None})
        menunggu = cs.get("pend") is not None and cs.get("pos") is None; was = bool(cs.get("rev_pend")); T = D["T"][i]
        super().step_fill_exit(coin, i, D)
        p = cs.get("pos")
        if menunggu and cs.get("pend") is None:
            terisi = (p is not None and p[3] == T) or (p is None and self.trades and self.trades[-1][0] == coin and self.trades[-1][3] == T)
            if terisi:
                # catatan riset: SL di candle isi menghapus jendela revenge yang baru dibuat close() -> dipertahankan sama
                cs["rev"] = None
                if was and p is not None: ext(p)["rev"] = True
            cs["rev_pend"] = False
        if p is not None and p[3] < T and self._baru(p):
            r0 = sb.pos_r0(p); x = ext(p); d, e = p[0], p[1]
            x["mfe"] = max(x.get("mfe", 0.0), (D["H"][i] - e) / r0 if d == 1 else (e - D["L"][i]) / r0)

    def step_check(self, coin, i, D, allow_new):
        cs = self.s["coins"].setdefault(coin, {"pend": None, "pos": None}); p = cs.get("pos"); T, C = D["T"][i], D["C"][i]
        if p is not None:
            lama = p[2]; x = sb.pos_ext(p); kunci = False
            if self._baru(p) and x.get("mfe", 0) >= B_KUNCI:
                r0 = sb.pos_r0(p); lk = p[1] + p[0] * K_KUNCI * r0
                if (lk - p[2]) * p[0] > 0: p[2] = lk; ext(p)["lock"] = lk; kunci = True
            asli, geser = self.notify, []
            if kunci: self.notify = lambda kind, c, **k: geser.append(k) if kind == "trail" else asli(kind, c, **k)
            try: super().step_check(coin, i, D, allow_new)
            finally: self.notify = asli
            if kunci and cs.get("pos") is not None:           # satu pesan: dari SL lama ke SL akhir (kunci, atau trailing bila lebih jauh)
                sl = cs["pos"][2]
                self.notify("trail", coin, d=p[0], sl=sl, old=lama, t=T, entry=p[1], r0=sb.pos_r0(p), lewat=(C - sl) * p[0] <= 0)
            return
        r = cs.get("rev")
        if r:
            if T > r["until"]: cs["rev"] = None
            else:
                d = r["d"]; a = i - REV_N + 1; lv = max(D["H"][a:i + 1]) if d == 1 else min(D["L"][a:i + 1]); ok = (C - lv) * d < 0
                if ok and d == -1:
                    f = self.funding_fn(coin, T); ok = f is not None and f > 0
                old = cs.get("pend")
                if ok and allow_new(coin, old):
                    new = [d, lv, lv - d * REV_ATR * D["A"][i]]
                    if not old or abs(new[1] - old[1]) > 1e-12 or new[0] != old[0]:
                        self.notify("order", coin, d=d, entry=lv, sl=new[2], t=T, replace=bool(old), old=old, price=C)
                    cs["pend"] = new; cs["rev_pend"] = True
                    return
        cs["rev_pend"] = False
        super().step_check(coin, i, D, allow_new)
