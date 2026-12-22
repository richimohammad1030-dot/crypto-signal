"""Uji aturan KIRIM bot FX (pra-daftar kirim_dekat_pradaftar.md). Pemakaian: python kirim_dekat.py <repo> <folder npz M5 Exness> [hasil.json]"""
import sys, os, json, gzip, glob, collections, datetime as dt
import numpy as np
R, EXM = sys.argv[1:3]; sys.path[:0] = [R, R + "/forex_major"]
import fx_live as F, backtest as B, libur
USD = B.usd_dir; HM = lambda h, m=0: ((h - 7) * 60 + m) * 60                     # jam WIB -> detik dari 00:00 UTC
TELAT = 15 * 60; END = HM(23)
class S: pass
def siapkan():
    out = {}
    for p in F.PAIRS:
        r = []
        for f in sorted(glob.glob(f"{R}/forex_major/data/{p}_h1_*.gz")): r += json.load(gzip.open(f, "rt"))
        P = B.Pair(p, r); idx, D = B.prev_daily(P); A = B.atr(D); wk = (D["t"] // 86400 + 3) // 7
        z = [np.load(f) for f in sorted(glob.glob(f"{EXM}/{p}c_*.npz"))]; q = S(); q.p = p; q.sp = B.SPREAD[p] * B.PIP[p]
        q.t = np.concatenate([x["t"] for x in z]); o = np.argsort(q.t)
        for k in "tohlc": setattr(q, k, np.concatenate([x[k] for x in z])[o])
        q.L = {}
        for d, j in idx.items():
            if j < 110 or (d + 3) % 7 in (0, 5, 6) or libur.nama_utc("fx", d * 86400): continue
            m = wk == (d + 3) // 7 - 1
            if not m.any(): continue
            a0, a1 = np.searchsorted(q.t, d * 86400), np.searchsorted(q.t, d * 86400 + END)
            if a1 - a0 < 150: continue
            ph, pl = D["h"][m].max(), D["l"][m].min()
            q.L[d] = dict(a=A[j], a0=a0, a1=a1, lv=[(1, ph)] * bool(D["h"][j] < ph) + [(-1, pl)] * bool(D["l"][j] > pl))
        out[p] = q
    return out
def sembul(q, L, s, lv, t0, t1):
    """indeks candle pertama yang menembus level di [t0, t1)."""
    i, j = np.searchsorted(q.t, t0), min(np.searchsorted(q.t, t1), L["a1"]); i = max(i, L["a0"])
    w = np.flatnonzero(q.h[i:j] >= lv) if s > 0 else np.flatnonzero(q.l[i:j] <= lv)
    return i + int(w[0]) if len(w) else None
def keluar(q, L, s, i, px, sl, tp, be):
    r0 = abs(px - sl); e = L["a1"]; stop = sl; pindah = False
    for k in range(i, e):
        if (q.l[k] <= stop) if s > 0 else (q.h[k] >= stop):
            x = (min(stop, q.o[k]) if s > 0 else max(stop, q.o[k])) if k > i else stop
            return s * (x - px) / r0 - q.sp / r0, "be" if pindah else "sl", k
        if k > i and ((q.h[k] >= tp) if s > 0 else (q.l[k] <= tp)): return s * (tp - px) / r0 - q.sp / r0, "tp", k
        if be and not pindah and ((q.h[k] >= px + be * r0) if s > 0 else (q.l[k] <= px - be * r0)): stop, pindah = px, True
    return s * (q.c[e - 1] - px) / r0 - q.sp / r0, "close", e - 1
UT, SU = (.3, .6, .5), (.3, .8, 0)
def buka(q, L, s, i, px, cfg, strat):
    a = L["a"]; R_, why, k = keluar(q, L, s, i, px, px - s * cfg[0] * a, px + s * cfg[1] * a, cfg[2])
    return dict(p=q.p, s=s, t=int(q.t[i]), tx=int(q.t[k]) + 300, R=float(R_), why=why, st=strat)
def lanjut(Q, tr):
    out = []
    for x in tr:
        d = x["t"] // 86400
        if x["why"] != "tp" or x["tx"] % 86400 >= HM(20): continue
        q = Q[x["p"]]; L = q.L[d]; ton = -(-x["tx"] // 3600) * 3600 + TELAT; i = np.searchsorted(q.t, ton)
        if i < L["a1"] - 1: out.append(buka(q, L, x["s"], i, q.o[i], (.4, .3, 0), "B3"))
    return out
def lama(Q, d, mulai, sus):
    raw = []
    for q in Q.values():
        L = q.L.get(d)
        if not L: continue
        c = [(sembul(q, L, s, lv, d * 86400 + mulai, d * 86400 + HM(14)), s, lv) for s, lv in L["lv"] if mulai == 0 or sembul(q, L, s, lv, d * 86400, d * 86400 + mulai) is None]
        c = [x for x in c if x[0] is not None]
        if c: i, s, lv = min(c); raw.append(buka(q, L, s, i, lv if (q.o[i] - lv) * s <= 0 else q.o[i], UT, "N3"))
    n, u, m = 0, collections.Counter(), []
    for x in sorted(raw, key=lambda x: x["t"]):
        g = USD(x["p"], x["s"])
        if n < 2 and u[g] < 2: n += 1; u[g] += 1; m.append(x)
    isi = {x["p"] for x in m}; k = 0
    for q in Q.values():
        L = q.L.get(d)
        if not L or q.p in isi: continue
        c = [(sembul(q, L, s, lv, d * 86400 + sus, d * 86400 + END), s, lv) for s, lv in L["lv"] if sembul(q, L, s, lv, d * 86400, d * 86400 + sus) is None]; k += bool(c)
        c = [x for x in c if x[0] is not None]
        if c: i, s, lv = min(c); m.append(buka(q, L, s, i, lv if (q.o[i] - lv) * s <= 0 else q.o[i], SU, "SUS"))
    return m, sum(bool(q.L.get(d) and q.L[d]["lv"]) for q in Q.values()) + k
def baru(Q, d, x, jenis, catat=None):
    kirim, tr, pakai, u = 0, [], set(), collections.Counter()
    for h in range(7, 22):
        T = d * 86400 + HM(h); C = []
        for q in Q.values():
            L = q.L.get(d)
            if not L or q.p in pakai: continue
            i = np.searchsorted(q.t, T)
            if i >= L["a1"] or i == 0: continue
            px = q.c[i - 1]
            for s, lv in L["lv"]:
                b = sembul(q, L, s, lv, d * 86400, T); jr = (lv - px) * s / L["a"]
                if jenis == "N" and b is None and 0 <= jr <= x: C.append((jr, q, L, s, lv, i))
                if jenis == "M" and b is not None and q.t[b] >= T - 3600 and 0 <= -jr <= x: C.append((-jr, q, L, s, lv, i))
        for jr, q, L, s, lv, i in sorted(C, key=lambda c: c[0]):
            g = USD(q.p, s)
            if q.p in pakai or u[g] >= 2 or len(pakai) >= 4: continue
            cfg = UT if h < 14 else SU; st = "N3" if h < 14 else "SUS"; j = np.searchsorted(q.t, T + TELAT)
            if j >= L["a1"] - 1: continue
            if jenis == "N":
                lewat = sembul(q, L, s, lv, T, T + TELAT) is not None
                pakai.add(q.p); u[g] += 1; kirim += 1
                b = None if lewat else sembul(q, L, s, lv, T + TELAT, d * 86400 + END)
                if catat is not None: catat.append((h, jr, b is not None, lewat))
                if b is not None: tr.append(buka(q, L, s, b, lv if (q.o[b] - lv) * s <= 0 else q.o[b], cfg, st))
            else: pakai.add(q.p); u[g] += 1; kirim += 1; tr.append(buka(q, L, s, j, q.o[j], cfg, st))
    return tr, kirim
def baru2(Q, d, x, langkah, jeda, akhir, mkt, catat=None):
    """Tahap 2: cek tiap `langkah` detik, order terpasang `jeda` detik kemudian, kirim terakhir jam `akhir` WIB; mkt = batas ATR masuk MARKET bila sudah tembus."""
    kirim, tr, pakai, u = 0, [], set(), collections.Counter(); T = d * 86400
    A = [(q, q.L[d], s, lv, sembul(q, q.L[d], s, lv, d * 86400, d * 86400 + END)) for q in Q.values() if q.L.get(d) for s, lv in q.L[d]["lv"]]
    while T <= d * 86400 + HM(akhir):
        C = []
        for q, L, s, lv, b in A:
            if q.p in pakai or (b is not None and q.t[b] < T): continue
            i = np.searchsorted(q.t, T)
            if i >= L["a1"] or i == 0: continue
            jr = (lv - q.c[i - 1]) * s / L["a"]
            if 0 <= jr <= x: C.append((jr, q.p, q, L, s, lv, b))
        for jr, p, q, L, s, lv, b in sorted(C, key=lambda c: c[:2]):
            g = USD(p, s)
            if p in pakai or u[g] >= 2 or len(pakai) >= 4: continue
            siang = T < d * 86400 + HM(14); cfg, st = (UT, "N3") if siang else (SU, "SUS"); j = np.searchsorted(q.t, T + jeda)
            if j >= L["a1"] - 1: continue
            pakai.add(p); u[g] += 1; kirim += 1; isi = False
            if b is not None and q.t[b] < T + jeda:
                if (q.o[j] - lv) * s <= mkt * L["a"]:
                    if (q.o[j] - lv) * s >= 0: tr.append(buka(q, L, s, j, q.o[j], cfg, st)); isi = True
                    else:
                        k = sembul(q, L, s, lv, T + jeda, d * 86400 + END)
                        if k is not None: tr.append(buka(q, L, s, k, lv if (q.o[k] - lv) * s <= 0 else q.o[k], cfg, st)); isi = True
            elif b is not None: tr.append(buka(q, L, s, b, lv if (q.o[b] - lv) * s <= 0 else q.o[b], cfg, st)); isi = True
            if catat is not None: catat.append(((T - d * 86400) // 3600 + 7, jr, isi))
        T += langkah
    return tr, kirim
def isi_kosong(Q, d, arah):
    C = []
    for q in Q.values():
        L = q.L.get(d)
        if not L: continue
        i = np.searchsorted(q.t, d * 86400 + HM(15)); px = q.c[i - 1]
        C += [(abs(lv - px) / L["a"], q.p, s, i) for s, lv in L["lv"]]
    if not C: return []
    _, p, s, i = min(C); q = Q[p]; return [buka(q, q.L[d], s * arah, i + 3, q.o[i + 3], SU, "F")]
thn = lambda d: (dt.date(1970, 1, 1) + dt.timedelta(d)).year
def nilai(nm, tr, kirim, hari, sinyal_hari):
    s = f"{nm:<26}"
    for a, b in ((2019, 2022), (2023, 2026)):
        x = sorted([t for t in tr if a <= thn(t["t"] // 86400) <= b], key=lambda t: t["tx"]); r = np.array([t["R"] for t in x]); y = 4 if a == 2019 else 3.9; e = np.cumsum(r)
        k = sum(v for d, v in kirim.items() if a <= thn(d) <= b); hr = [d for d in hari if a <= thn(d) <= b]; nz = sum(kirim.get(d, 0) > 0 for d in hr)
        inti = sum(t["st"] in ("N3", "SUS") for t in x)
        s += f"| n {len(r):4d} R/thn {r.sum()/y:+6.1f} PF {r[r>0].sum()/-r[r<0].sum():.2f} WR {np.mean(r>0):.0%} DD {np.max(np.maximum.accumulate(np.r_[0,e])[1:]-e):4.1f} terisi {inti/max(k,1):4.0%} sinyal/hr {k/len(hr):4.2f} hari ada {nz/len(hr):4.0%} "
    print(s, flush=True)
def tahap2(Q, hari):
    for x in (.05, .1, .15, .2):
        for lk, jd in ((3600, 900), (900, 600), (900, 300)):
            for ak in (15, 18, 21):
                tr, k = [], {}
                for d in hari: y, k[d] = baru2(Q, d, x, lk, jd, ak, .1); tr += y
                nilai(f"x{x} cek{lk//60}m jeda{jd//60}m s/d{ak}", tr, k, hari, None)
if __name__ == "__main__":
    Q = siapkan(); hari = sorted({d for q in Q.values() for d in q.L}); print("hari Sel-Jum", len(hari), thn(hari[0]), thn(hari[-1]))
    if "tahap2" in sys.argv: tahap2(Q, hari); sys.exit()
    for nm, a, b in (("P0 backtest", 0, HM(15)), ("P1 kenyataan sekarang", HM(8, 20), HM(15, 15))):
        tr, k = [], {}
        for d in hari: x, k[d] = lama(Q, d, a, b); tr += x
        nilai(nm, tr, k, hari, None); nilai(nm + " +LANJUT", tr + lanjut(Q, tr), k, hari, None)
    KOS = {}
    for j, X in (("N", (.05, .1, .15, .2, .3)), ("M", (.05, .1, .2))):
        for x in X:
            tr, k, C = [], {}, []
            for d in hari: y, k[d] = baru(Q, d, x, j, C); tr += y
            nilai(f"{j}({x})", tr, k, hari, None); nilai(f"{j}({x}) +LANJUT", tr + lanjut(Q, tr), k, hari, None); KOS[j, x] = [d for d in hari if not k[d]]
            if j == "N": print("     peluang terisi per jam kirim:", {h: f"{np.mean([c[2] for c in C if c[0]==h]):.0%}/{sum(c[0]==h for c in C)}" for h in range(7, 22) if any(c[0] == h for c in C)}, "lewat duluan", f"{np.mean([c[3] for c in C]):.0%}")
    for ar in (1, -1):
        tr, k = [], {}
        for d in hari: y = isi_kosong(Q, d, ar); k[d] = len(y); tr += y
        nilai(f"F arah {ar:+d} semua hari", tr, k, hari, None); s = set(KOS["N", .1]); nilai(f"F arah {ar:+d} hari kosong", [t for t in tr if t["t"] // 86400 in s], {d: 1 for d in s}, sorted(s), None)
