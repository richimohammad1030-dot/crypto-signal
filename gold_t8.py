"""XAU-T8 SATU SINYAL (live sejak sinyal pertama Januari 2027). Lapisan di atas gold_bot.GoldV2; entry, SL, dan jam sinyal mesin dasar TIDAK berubah. Yang ditambah:
  UKURAN  bobot risiko per trade = rata-rata 5 konfigurasi (riset/xau/eksperimen/kandidat_xau_t8.json): naik/turun menurut laba tahun berjalan, PF 365 hari,
          dan jeda setelah 8 rugi beruntun. Lantai 0,2 (tidak pernah nol, supaya tiap hari tetap ada sinyal). Risiko nyata 0,1%-1,0%.
  KUNCI   bila mayoritas konfigurasi sedang rugi >= 5 kali beruntun: posisi yang sudah pernah +0,3R -> SL ke untung bersih +0,15R.
  ID      sinyal tambahan 15:00 WIB (jarang, +-5x setahun): rentang kemarin di dalam rentang lusa, dan harga 15:00 keluar dari rentang lusa -> ikut arah. SL 1 ATR,
          tutup 23:00. Maks 2 posisi per hari tetap berlaku.
Beda dengan bayangan XAU-T8: modul tren emas multi-hari (menginap) TIDAK dipakai karena melanggar aturan tutup 23:00 pemilik.
Riwayat 5 konfigurasi dihitung ulang tiap malam oleh riset/xau/t8_bibit.py -> riset/harian/xau_t8_bibit.json, lalu dilanjutkan bot sepanjang hari."""
import bisect, datetime as dt, json, os, time
import gold_bot as g

BIBIT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "riset", "harian", "xau_t8_bibit.json")
B_KUNCI, K_KUNCI, BIAYA, BIAYA_X, N_KUNCI, LANTAI, MAKS_HARI, NMIN = 0.3, 0.15, 0.40, 0.02, 5, 0.2, 2, 10
JAM_ID, SL_ID = 7, 1.0                      # keputusan di close candle 07 UTC (15:00 WIB)
tahun = lambda t: (dt.datetime.fromtimestamp(t, dt.timezone.utc) + dt.timedelta(hours=7)).year


def bobot(c, t0):
    """Ukuran satu konfigurasi (sama dengan cepat_t8.pipa)."""
    if "h" in c:                                  # hitung penuh (bibit malam & uji): jendela 365 hari tepat; di bot = jumlah dari bibit + trade hari ini
        while c["h"] and c["h"][0][0] < t0 - 365 * 86400: c["h"].pop(0)
        c["a"] = sum(max(q, 0.0) for _, q in c["h"]); c["b"] = -sum(min(q, 0.0) for _, q in c["h"]); c["n"] = len(c["h"])
    if c["jeda"]: return 0.0
    x = c["R0"] / 0.5 * (1.0 if c["ytd"].get(str(tahun(t0)), 0.0) < c["L"] else c["wlo"])
    if c["n"] >= NMIN and c["b"] > 0 and c["a"] / c["b"] < 1.0: x *= 0.5
    return x


def catat(c, t1, r, w):
    """Satu trade tutup: r = R bersih x bobot dasar x faktor rezim; w = bobot() saat masuk."""
    c["run"] = c["run"] + 1 if r < 0 else 0
    if w > 0:
        q = r * w; y = str(tahun(t1)); c["ytd"][y] = c["ytd"].get(y, 0.0) + q * 0.5
        if r < 0: c["rn"] += 1
        else: c["rn"] = 0; c["jeda"] = False
        if c["kj"] > 0 and c["rn"] >= c["kj"]: c["jeda"] = True
        if "h" in c: c["h"].append((t1, q))
        c["a"] += max(q, 0.0); c["b"] += max(-q, 0.0); c["n"] += 1
    elif c["jeda"] and r > 0: c["jeda"] = False


def awal(konfig):
    """Catatan kosong untuk satu set konfigurasi (kandidat_xau_t8.json)."""
    return [dict(rez=[int(x) for x in c["basis"].split()[0][3:]], m=c["m"], kj=c["jeda"], R0=c["kunci"][0], L=float(c["kunci"][1]), wlo=c["kunci"][2],
                 run=0, rn=0, jeda=False, ytd={}, a=0.0, b=0.0, n=0, h=[]) for c in konfig]


class GoldT8(g.GoldV2):
    def __init__(self, state, notify, now=None, mulai=0, bibit=BIBIT):
        self.mulai, self.bibit = mulai, bibit
        self.t8 = state.setdefault("t8", {})
        super().__init__(state, notify, now)

    # ---- keputusan ukuran & kunci ----
    def putus(self, strat, t0, w=1.0, w_rez=1.0, induk=None):
        cf = self.t8.get("cf")
        if not cf: return dict(w=w, w8=1.0, kunci=False, f=[], wi=[], strat=strat)
        f = induk or [float(c["rez"][0] if strat == "MR" else c["rez"][1] if strat == "K6" else 1) if w_rez < 1 else 1.0 for c in cf]
        wi = [bobot(c, t0) for c in cf]; tot = sum(c["m"] * x for c, x in zip(cf, f))
        w8 = sum(a * b * c["m"] for a, b, c in zip(wi, f, cf)) / len(cf)
        return dict(w=w, w8=max(w8, LANTAI), kunci=tot > 0 and sum(c["m"] * x for c, x in zip(cf, f) if c["run"] >= N_KUNCI) >= tot / 2, f=f, wi=wi, strat=strat)

    def muat_bibit(self, t):
        """Sebelum sinyal 07:00: ambil riwayat konfigurasi hasil hitung malam bila mencakup trade terakhir bot."""
        if self.bibit is None: return
        try: B = json.load(open(self.bibit))
        except Exception as e: print("bibit T8 tidak terbaca:", e); return
        th = str(tahun(t + 3600)); K = B["cf"].get(th) or B["cf"].get(max(B["cf"]))
        if B["data_sampai"] < max(self.t8.get("t1", 0), t - 6 * 86400): print("bibit T8 lama, memakai catatan bot"); return
        self.t8["cf"] = json.loads(json.dumps(K)); self.t8["bibit"] = B["data_sampai"]

    # ---- pencatatan posisi nyata ----
    def _isi(self, kunci, k, p):
        self.t8[kunci] = dict(p, d=k["d"], e=k["entry"], sl=k["sl"], tp=k.get("tp"), r0=k["r0"], t0=k["t"], naik=False)
        hr = int(k["t"]) // 86400; n = self.t8.get("n") or [0, 0]
        self.t8["n"] = [hr, n[1] + 1] if n[0] == hr else [hr, 1]
        self.real("fill", d=k["d"], entry=k["entry"], sl=k["sl"], tp=k.get("tp"), t=k["t"], strat=p["strat"], w=p["w"] * p["w8"])

    def _tutup(self, kunci, ex, t1, why, potong=0.0):
        p = self.t8.pop(kunci); R = (ex - p["e"]) * p["d"] / p["r0"]; w = p["w"] * p["w8"]
        for c, f, wi in zip(self.t8.get("cf") or [], p["f"], p["wi"]):
            if f > 0: catat(c, t1, (R - potong - BIAYA / p["r0"]) * p["w"] * f, wi)
        self.t8["t1"] = int(t1)
        self.s.setdefault("hist", []).append(["XAU", p["d"], p["t0"], t1, p["e"], ex, round(R * w, 3), p["strat"], round(w, 4)])
        self.real("exit", d=p["d"], entry=p["e"], exit=ex, R=R, t0=p["t0"], t=t1, why=why, r0=p["r0"], strat=p["strat"], w=w)

    def _kunci(self, kunci, i, T, O, H, L, C):
        """Dipanggil SEBELUM candle diproses mesin. True bila posisi ditutup di titik kunci."""
        p = self.t8.get(kunci)
        if not p or not p["kunci"] or T[i] <= p["t0"]: return False
        d, e, r0 = p["d"], p["e"], p["r0"]; k = K_KUNCI + BIAYA / r0 + BIAYA_X; lv = e + d * k * r0
        if p["naik"]:
            if (O[i] - lv) * d <= 0: self._tutup(kunci, O[i], T[i], "untung dikunci", BIAYA_X); return True
            if (L[i] <= lv if d == 1 else H[i] >= lv): self._tutup(kunci, lv, T[i], "untung dikunci", BIAYA_X); return True
        return False

    def _naik(self, kunci, i, T, H, L, C):
        """Sesudah candle: sudah pernah +0,3R -> SL pindah ke titik kunci mulai candle berikutnya."""
        p = self.t8.get(kunci)
        if not p or not p["kunci"] or p["naik"] or T[i] <= p["t0"]: return
        d, e, r0 = p["d"], p["e"], p["r0"]
        if ((H[i] - e) if d == 1 else (e - L[i])) / r0 >= B_KUNCI:
            lv = e + d * (K_KUNCI * r0 + BIAYA + BIAYA_X * r0); lama, p["sl"], p["naik"] = p["sl"], lv, True
            self.real("geser", d=d, entry=e, old=lama, sl=lv, t=T[i], strat=p["strat"], lewat=(C[i] - lv) * d <= 0)

    # ---- penerusan dari mesin dasar ----
    def _wrap(self, jenis):
        asli = super()._wrap(jenis)
        if jenis != "dasar": return asli
        def f(kind, **k):
            if k.get("t", 0) < self.mulai or (kind == "exit" and k["t0"] < self.mulai) or (kind == "expire" and self.t_kini < self.mulai): return asli(kind, **k)
            h = self.s.get("hari") or {}
            if kind == "exit":
                if (self.t8.get("pos") or {}).get("t0") == k["t0"]: self._tutup("pos", k["exit"], k["t"], k["why"])
                else: self.sd.pop("rev_wait", None)              # sudah ditutup di titik kunci (atau tidak pernah dikirim): tanpa sinyal lanjutan
                return
            if h.get("telat"): return
            if kind == "order":
                p = k["pend"]; st = p.get("mode") or p.get("strat", "K6")
                if st in ("SUS", "REV") and self.now is not None and self.now - (k["t"] + 3600) >= g.SUS_LATE_S:
                    h["telat"] = True; self.real("late", t=k["t"], strat=st); return
                q = self.putus(st, k["t"] + 3600, p.get("w", 1.0), p.get("w_rez", 1.0), self.t8.get("f_induk") if st == "REV" else None)
                self.t8["pend"] = q; p["w8"] = q["w8"]
                return self.real("order", **dict(k, pend=dict(p, w=q["w"] * q["w8"])))
            if kind == "fill":
                q = self.t8.pop("pend", None) or self.putus(k.get("strat", "K6"), k["t"], k.get("w", 1.0))
                self.t8["f_induk"] = q["f"] or None
                return self._isi("pos", dict(k, r0=abs(k["entry"] - k["sl"])), q)
            if kind in ("skip", "expire"): self.t8.pop("pend", None)
            self.real(kind, **k)
        return f

    # ---- sinyal tambahan 15:00 WIB (inside day) ----
    def _id(self, i, T, H, L, C, A):
        t = T[i]; hari = int(t) // 86400
        if (hari + 3) % 7 >= 5: return
        if hari not in self._hl: return
        ls = [x for x in self._lengkap[max(0, bisect.bisect_left(self._lengkap, hari) - 25):bisect.bisect_left(self._lengkap, hari)]]
        if len(ls) < 21: return
        y, m = self._hl[ls[-1]], self._hl[ls[-2]]
        if not (y[0] <= m[0] and y[1] >= m[1]): return
        d = 1 if C[i] > m[0] else -1 if C[i] < m[1] else 0
        n = self.t8.get("n") or [0, 0]; n = (n[1] if n[0] == hari else 0) + (1 if (self.sd.get("pend") or {}).get("mode") in ("SUS", "REV") else 0)
        if not d or n >= MAKS_HARI or SL_ID * A[i] <= 0.5: return
        if self.now is not None and self.now - (t + 3600) >= g.SUS_LATE_S: self.real("late", t=t, strat="SUS"); return
        q = self.putus("ID", t + 3600); self.t8["pend2"] = dict(q, mode="ID", d=d, dist=SL_ID * A[i], t=t, px=C[i], a=A[i], rsi=round(self.ed.R2[i], 1))
        self.real("order", pend=dict(self.t8["pend2"], w=q["w8"]), t=t, price=C[i])

    def _id_langkah(self, i, T, O, H, L, C):
        q = self.t8.pop("pend2", None); t = T[i]
        if q and int(t) // 86400 == int(q["t"]) // 86400:
            e = O[i]; self._isi("pos2", dict(d=q["d"], entry=e, sl=e - q["d"] * q["dist"], tp=None, t=t, r0=q["dist"]), {k: q[k] for k in ("w", "w8", "kunci", "f", "wi", "strat")})
        p = self.t8.get("pos2")
        if not p or self._kunci("pos2", i, T, O, H, L, C): return
        sl = p["e"] - p["d"] * p["r0"]
        if (L[i] <= sl if p["d"] == 1 else H[i] >= sl): self._tutup("pos2", sl, t, "kena SL")
        elif (t // 3600) % 24 == g.CLOSE_HOUR_UTC: self._tutup("pos2", C[i], t, "ditutup jam 23:00")
        else: self._naik("pos2", i, T, H, L, C)

    def run(self, rows, since):
        hl, n = {}, {}
        for r in rows:
            k = int(r[0]) // 86400; n[k] = n.get(k, 0) + 1; a = hl.get(k); hl[k] = [max(a[0], r[2]), min(a[1], r[3])] if a else [r[2], r[3]]
        self._hl, self._lengkap = hl, sorted(k for k in hl if n[k] >= 12)
        lama = self.ed.step
        def langkah(i, T, O, H, L, C, A):
            t = self.t_kini = T[i]
            if t < self.mulai: return lama(i, T, O, H, L, C, A)
            if (t // 3600) % 24 == g.PLACE_HOUR_UTC: self.muat_bibit(t)
            self._kunci("pos", i, T, O, H, L, C)
            lama(i, T, O, H, L, C, A); self._naik("pos", i, T, H, L, C)
            self._id_langkah(i, T, O, H, L, C)
            if (t // 3600) % 24 == JAM_ID and not (self.s.get("hari") or {}).get("telat"): self._id(i, T, H, L, C, A)
        self.ed.step = langkah
        try: px = super().run(rows, since)
        finally: self.ed.step = lama
        if rows and rows[-1][0] >= self.mulai:                    # tampilan (web, aplikasi, pesan): ukuran akhir, dan posisi yang masih nyata saja
            p, q = self.s.get("pend"), self.t8.get("pos")
            if p: self.s["pend"] = dict(p, w=p.get("w", 1.0) * p.get("w8", 1.0))
            lihat = lambda z: None if not z else {k: z[k] for k in ("d", "e", "sl", "tp", "r0", "t0", "strat")} | {"w": z["w"] * z["w8"]}
            if not self.s.get("pos") or self.s["pos"]["t0"] >= self.mulai: self.s["pos"] = lihat(q)
            self.s["pos2"] = lihat(self.t8.get("pos2")); z = self.t8.get("pend2"); self.s["pend2"] = dict(z, w=z["w8"]) if z else None
        return px
