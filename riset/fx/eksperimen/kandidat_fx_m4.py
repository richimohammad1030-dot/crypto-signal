"""KANDIDAT FX M4 (bayangan, uji maju sejak 23 Des 2026; disetujui pemilik 22 Des 2026). Bot FX live TIDAK berubah.
Gabungan 9 gaya, bobot dipilih walk-forward & DIBEKUKAN (kandidat_fx_m4.json). Bukti: riset/push_2026_12_22/LAPORAN_T1T8.md (6/7, T1 gagal di 2023 & 2025).
 SUS  : SUSULAN + LANJUT mesin live, TP penuh +1,0R, isi SUSULAN s.d. 21:00 WIB, biaya/R <= 0,10, cap 3 searah USD
 K1   : gotobi, BUY USDJPY 18:00 UTC sebelum tanggal 5/10/../30 -> 00:55 UTC, SL 0,5 ATR14
 K6   : selisih saham 12 bulan (indeks lokal - US500), EUR GBP JPY AUD, mingguan, SL 3 ATR
 DIP  : US500 & USTEC RSI2 < 15 di atas MA200 · Q1: tutup terendah 5 hari di atas MA200 (keluar tutup > MA5 / 10 hari, SL 3 ATR)
 N1   : 24 jam sebelum FOMC · N2: awal bulan (3 hari kerja) · N7: hari kerja sebelum libur bursa AS
Data D = {simbol: (t, o, h, l, c, s)} bar M5 bid UTC, s = spread rata-rata. r = R bersih (spread asli masuk & keluar + slip)."""
import os, sys, json, numpy as np, pandas as pd
from pandas.tseries.holiday import AbstractHolidayCalendar, Holiday, nearest_workday, USMartinLutherKingJr, USPresidentsDay, GoodFriday, USMemorialDay, USLaborDay, USThanksgivingDay
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); import t7_keluar_fx as T, backtest as B, fx_live as FL
CF = json.load(open(os.path.join(HERE, "kandidat_fx_m4.json"))); FX7 = list(FL.PAIRS); IDX = ("SPXUSD", "NSXUSD"); LOK = dict(EURUSD="GRXEUR", GBPUSD="UKXGBP", USDJPY="JPXJPY", AUDUSD="AUXAUD"); NY = "America/New_York"
class NYSE(AbstractHolidayCalendar): rules = [Holiday("NY", month=1, day=1, observance=lambda d: d + pd.Timedelta(days=1) if d.weekday() == 6 else d), USMartinLutherKingJr, USPresidentsDay, GoodFriday, USMemorialDay, Holiday("J", month=6, day=19, start_date="2022-01-01", observance=nearest_workday), Holiday("I", month=7, day=4, observance=nearest_workday), USLaborDay, USThanksgivingDay, Holiday("X", month=12, day=25, observance=nearest_workday)]
LB = NYSE().holidays("2025-01-01", "2029-12-31"); BD = pd.offsets.CustomBusinessDay(holidays=list(LB)); U = lambda d, z, h, m=0: int(pd.Timestamp(d.year, d.month, d.day, h, m, tz=z).timestamp()); US = lambda p: 1 if p.startswith("USD") else -1
class Mesin:
    def __init__(self, D): self.D, self._d = D, {}; self.akhir = {p: int(v[0][-1]) + 300 for p, v in D.items()}
    def d1(self, p):
        if p in self._d: return self._d[p]
        t, o, h, l, c = self.D[p][:5]; d = t // 86400; wd = (d + 3) % 7; d = np.where(wd == 6, d + 1, d); d = np.where(wd == 5, -1, d); k = d >= 0
        f = pd.DataFrame(dict(d=d[k], t=t[k], o=o[k], h=h[k], l=l[k], c=c[k])); g = f.groupby("d"); r = pd.DataFrame(dict(o0=g.o.first(), h=g.h.max(), l=g.l.min(), c=g.c.last(), n=g.o.size())); m = f[f.t % 86400 // 3600 < 20]; m = m[m.t // 86400 == m.d]
        r["o"] = m.groupby("d").o.first(); r["o"] = r.o.fillna(r.o0); r = r[r.n >= 24]; pc = r.c.shift(1); r["tr"] = pd.concat([r.h - r.l, (r.h - pc).abs(), (r.l - pc).abs()], axis=1).max(axis=1); r["a"] = r.tr.rolling(14).mean().shift(1); r["hari"] = r.index.astype(np.int64); self._d[p] = r; return r
    def atr(self, p, ts): r = self.d1(p); j = np.searchsorted(r.hari.values, ts // 86400, side="right") - 1; return r.a.values[j] if j >= 0 else np.nan
    def biaya(self, p, i, j):
        s = self.D[p][5]; e = self.D[p][1][i]; return (s[i] + s[min(j, len(s) - 1)]) / 2 + (.25e-4 * e if p in IDX else .2 * (.01 if p.endswith("JPY") else 1e-4))
    def jalan(self, p, t0, d, r0, tutup, nm):
        t, o, h, l, c = self.D[p][:5]; i = int(np.searchsorted(t, t0)); j = int(np.searchsorted(t, tutup))
        if i >= len(t) or t[i] > t0 + 7200 or not np.isfinite(r0) or r0 <= 0 or tutup <= t0: return []
        e = o[i]; sl = e - d * r0; a = (l[i:j] <= sl) if d > 0 else (h[i:j] >= sl); terbuka = False
        if a.any(): k = i + int(a.argmax()); q = min(sl, o[k]) if d > 0 else max(sl, o[k]); u = t[k] + 300
        elif j < len(t): k, q, u = j, o[j], t[j]
        else: k, q, u, terbuka = len(t) - 1, c[-1], t[-1], True
        return [dict(t0=int(t[i]), t1=int(u), r=float((d * (q - e) - self.biaya(p, i, k)) / r0), s=nm, p=p, d=d, e=float(e), sl=float(sl), buka=terbuka)]
    def tr(self, p, t0, d, k, t1, nm): return self.jalan(p, t0, d, k * self.atr(p, t0), t1, nm)
    def sus(self):
        P = [B.Pair(p, np.column_stack(self.D[p][:5])) for p in FX7]; sp = {q.name: q.spread for q in P}; out = []
        for x in T.mentah(P):
            if x["strat"] == "N3" or (x["strat"] == "SUS" and x["t0"] % 86400 >= 50400) or x["sp"] > .10: continue
            p = x["pair"]; t, o, h, l, c = self.D[p][:5]; i, j = np.searchsorted(t, x["t0"]) + 1, np.searchsorted(t, x["t1"]); d, e, r0 = x["d"], float(x["e"]), float(x["r0"]); q = e + d * r0; r, u = float(x["r"]), int(x["t1"])
            if j > i:
                b = (h[i:j - 1] >= q) if d > 0 else (l[i:j - 1] <= q)
                if b.any(): r, u = 1.0 - float(x["sp"]), int(t[i + b.argmax()]) + 300
            a, z = max(np.searchsorted(t, x["t0"], side="right") - 1, 0), max(np.searchsorted(t, u - 1, side="right") - 1, 0); out.append(dict(t0=int(x["t0"]), t1=u, r=r + sp[p] / r0 - self.biaya(p, a, z) / r0, s="SUS", p=p, d=d, e=e, sl=e - d * r0, u=d * US(p), buka=False))
        buka, o2 = [], []
        for x in sorted(out, key=lambda x: x["t0"]):
            buka = [y for y in buka if y["t1"] > x["t0"]]
            if sum(y["u"] == x["u"] for y in buka) >= 3: continue
            buka.append(x); o2.append(x)
        return o2
    def hari(self, z): a, b = self.D["USDJPY"][0][0], self.akhir["NSXUSD"]; return pd.date_range(pd.Timestamp(a, unit="s").normalize(), pd.Timestamp(b, unit="s").normalize(), freq=z)
    def K1(self): return [x for g in CF["gotobi"] for d in [pd.Timestamp(g)] for x in self.tr("USDJPY", U(d - pd.offsets.BDay(1), "UTC", 18), 1, .5, U(d, "UTC", 0, 55), "K1")]
    def K6(self):
        o = []; W = [d for d in self.hari("B") if d.weekday() == 0]; C = {p: pd.Series(self.d1(p).c.values, pd.to_datetime(self.d1(p).hari.values * 86400, unit="s")) for p in ("SPXUSD", *LOK.values())}
        def ret(ix, a, b): c = C[ix]; i, j = c.index.searchsorted(a, side="right") - 1, c.index.searchsorted(b, side="right") - 1; return np.nan if i < 0 or (b - c.index[j]).days > 6 else c.iloc[j] / c.iloc[i] - 1
        for p, ix in LOK.items():
            s = [np.sign(ret(ix, d - pd.DateOffset(months=12), d - pd.Timedelta(days=1)) - ret("SPXUSD", d - pd.DateOffset(months=12), d - pd.Timedelta(days=1))) for d in W]; i = 0
            while i < len(W):
                if not np.isfinite(s[i]) or not s[i]: i += 1; continue
                j = i + 1
                while j < len(W) and s[j] == s[i]: j += 1
                o += self.tr(p, U(W[i], "UTC", 1), int(-US(p) * s[i]), 3, U(W[j], "UTC", 1) if j < len(W) else 4102444800, "K6"); i = j
        return o
    def dip(self, nm):
        out = []
        for p in IDX:
            d = self.d1(p); c = d.c; v = c.values; x = c.diff(); up = x.clip(lower=0).ewm(alpha=.5, adjust=False).mean(); w = (-x.clip(upper=0)).ewm(alpha=.5, adjust=False).mean(); r2 = (100 - 100 / (1 + up / w)).values; m2, m5, lo, a = c.rolling(200).mean().values, c.rolling(5).mean().values, c.rolling(5).min().values, d.a.shift(-1).values.copy(); a[-1] = d.tr.rolling(14).mean().values[-1]; H = d.hari.values * 86400; bebas = 0
            for i in range(200, len(v)):
                m = int(H[i + 1]) if i + 1 < len(v) else int(H[i]) + 86400 * (3 if (H[i] // 86400 + 3) % 7 == 4 else 1)
                if m < bebas or not (v[i] > m2[i] and (r2[i] < 15 if nm == "DIP" else v[i] <= lo[i])): continue
                n = next((j for j in range(i + 1, min(i + 11, len(v))) if v[j] > m5[j]), i + 10); tt = int(H[n + 1]) if n + 1 < len(v) else 4102444800; y = self.jalan(p, m, 1, 3 * a[i], tt, nm)
                if y: out += y; bebas = 4102444800 if y[0]["buka"] else y[0]["t1"]
        return out
    def N1(self): return [x for m in CF["fomc"] for d in [pd.Timestamp(m)] for p in IDX for x in self.tr(p, U(d - BD, NY, 14), 1, 1.0, U(d, NY, 13, 55), "N1")]
    def N2(self): H = pd.date_range("2025-10-01", "2029-12-31", freq=BD); L = pd.Series(H, H).groupby(H.to_period("M")).last(); return [x for d in L for p in IDX for x in self.tr(p, U(d, NY, 15, 55), 1, 2.0, U(d + 3 * BD, NY, 15, 55), "N2")]
    def N7(self): return [x for h in LB for a in [pd.Timestamp(h) - BD] for p in IDX for x in self.tr(p, U(a - BD, NY, 15, 55), 1, 1.0, U(a, NY, 15, 55), "N7")]
    def semua(self): return sorted(self.sus() + self.K1() + self.K6() + self.dip("DIP") + self.dip("Q1") + self.N1() + self.N2() + self.N7(), key=lambda x: x["t0"])
def tertimbang(L, sejak):
    """bobot beku per tahun + monitor PF 365 hari (0,5x bila < 1, min 20 trade). L = trade sejak CF['hist_sampai']; riwayat sebelumnya dari CF['hist']."""
    H = {s: [tuple(x) for x in v] for s, v in CF["hist"].items()}
    for x in L:
        if x["t0"] >= CF["hist_sampai"] and not x["buka"]: H.setdefault(x["s"], []).append((x["t1"], x["r"]))
    out = []
    for x in L:
        y = str(pd.Timestamp(x["t0"], unit="s", tz="Asia/Jakarta").year); w = CF["bobot"].get(y, CF["bobot"][max(CF["bobot"])]).get(x["s"], 0)
        if x["t0"] < sejak or w < .02: continue
        z = [r for t, r in H.get(x["s"], []) if x["t0"] - 365 * 86400 <= t <= x["t0"]]
        if len(z) >= 20 and sum(r for r in z if r > 0) < -sum(r for r in z if r < 0): w *= .5
        out.append(dict(x, w=w, persen=x["r"] * w))
    return out
