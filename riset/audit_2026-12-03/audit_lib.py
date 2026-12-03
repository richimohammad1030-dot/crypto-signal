"""Kode AUDIT independen (tidak mengimpor t7_overlay / inti): statistik, lapis keluar, jeda."""
import datetime as dt, json
import numpy as np

WIB = dt.timezone(dt.timedelta(hours=7))
yr = lambda t: dt.datetime.fromtimestamp(int(t), WIB).year


def stats(tr, risk=1.0, y0=None, y1=None):
    tr = [x for x in tr if (y0 is None or yr(x["t0"]) >= y0) and (y1 is None or yr(x["t0"]) <= y1)]
    tr = sorted(tr, key=lambda x: x["t1"])
    r = np.array([x["r"] for x in tr], float)
    if len(r) == 0: return None
    eq = np.concatenate([[0.0], np.cumsum(r)])
    ddR = float(np.max(np.maximum.accumulate(eq) - eq))
    e = np.concatenate([[1.0], np.cumprod(1 + risk / 100 * r)])
    ddc = float(np.max(1 - e / np.maximum.accumulate(e))) * 100
    run = cur = 0
    for v in r:
        cur = cur + 1 if v < 0 else 0; run = max(run, cur)
    th = {}
    for x in tr: th[yr(x["t1"])] = th.get(yr(x["t1"]), 0.0) + x["r"]
    yrs = (tr[-1]["t1"] - tr[0]["t0"]) / (365.25 * 86400)
    w, l = r[r > 0].sum(), -r[r < 0].sum()
    return dict(n=len(r), wr=round(float((r > 0).mean()) * 100, 1), pf=round(float(w / l), 3) if l else 99,
                R=round(float(r.sum()), 1), Rthn=round(float(r.sum() / yrs), 2), pct=round(float(r.sum() / yrs * risk), 1),
                ddR=round(ddR, 2), dd_pct_nonkomp=round(ddR * risk, 1), dd_pct_komp=round(ddc, 1), runtun=run,
                minus=[y for y in sorted(th) if th[y] < 0], thn={y: round(v, 1) for y, v in sorted(th.items())})


def stres(tr, c):
    return [dict(x, r=x["r"] - c) for x in tr]


def tanpa_top(tr, frac=0.02):
    k = max(1, int(round(len(tr) * frac)))
    top = set(id(x) for x in sorted(tr, key=lambda x: -x["r"])[:k])
    return [x for x in tr if id(x) not in top]


def jeda(tr, k=3):
    """Implementasi ulang: setelah k kalah beruntun dari trade DIAMBIL yang sudah tutup sebelum t0, trade baru dilewati
    sampai satu trade yang dilewati (bayangan) tutup menang (juga diketahui sebelum t0)."""
    ev = sorted(tr, key=lambda x: (x["t0"]))
    closed = sorted(range(len(ev)), key=lambda i: ev[i]["t1"])
    taken = [False] * len(ev); out = []; p = 0; streak = 0; paused = False
    for i, x in enumerate(ev):
        while p < len(closed) and ev[closed[p]]["t1"] < x["t0"]:
            j = closed[p]; p += 1
            if taken[j]:
                streak = streak + 1 if ev[j]["r"] < 0 else 0
                if streak >= k: paused = True
            elif paused and ev[j]["r"] > 0:
                paused = False; streak = 0
        if not paused:
            taken[i] = True; out.append(x)
    return out


def lapis_audit(tr, kline, b=0.2, k=0.2, p=1.0, f=0.5, biaya_keluar=None, slip_kunci=0.0, incl_exit_candle=True):
    """Implementasi ulang lapis. biaya_keluar(x, harga) -> biaya R REAL (fee masuk+keluar) untuk keluar baru; None = 0,02R.
    incl_exit_candle: candle keluar asli ikut dicek (kunci bisa terjadi sebelum SL asli di candle itu: urutan kunci dulu
    karena untuk BUY harga harus lewat +k sebelum mencapai SL di bawah entry)."""
    out = []
    for x in tr:
        T, O, H, L = kline(x["koin"])
        e, d, r0 = x["e"], x["d"], x["r0"]
        i0 = np.searchsorted(T, x["t0"]); i1 = np.searchsorted(T, x["t1"])
        hi = i1 + 1 if incl_exit_candle else max(i1, i0 + 1)
        sl = slice(i0, hi)
        Tt, Oo, Hh, Ll = T[sl], O[sl], H[sl], L[sl]
        fav = ((Hh - e) / r0) if d == 1 else ((e - Ll) / r0)
        adv = ((Ll - e) / r0) if d == 1 else ((e - Hh) / r0)
        opn = (Oo - e) * d / r0
        n = len(Tt)
        lock_on = False; jx = None; rx = None
        for j in range(1, n):
            if lock_on:
                if opn[j] <= k: rx, jx = max(opn[j], -1.0) - slip_kunci, j; break
                if adv[j] <= k:
                    # di candle keluar asli: hanya bila keluar asli bukan TP/kunci yang lebih baik -> kunci dulu (urutan)
                    if j == n - 1 and x.get("rx_asli", -9) >= k: break   # stop asli (trailing) lebih tinggi dari kunci
                    rx, jx = k - slip_kunci, j; break
            if j == n - 1 and incl_exit_candle: break
            if fav[j] >= b: lock_on = True
        lim = jx if jx is not None else (n - 1)
        part = bool(np.any(fav[1:lim] >= p)) if lim > 1 else False
        if rx is not None:
            px = e + d * rx * r0
            c = biaya_keluar(x, px) if biaya_keluar else 0.02
            r_rest = rx - c
        else:
            r_rest = x["r"]
        if part:
            cpart = (biaya_keluar(x, e + d * p * r0, maker=True) if biaya_keluar else 0.02)
            r = f * (p - cpart) + (1 - f) * r_rest
        else:
            r = r_rest
        y = dict(x, r=r)
        if jx is not None: y["t1"] = int(Tt[jx]) + 1; y["kunci"] = True
        out.append(y)
    return sorted(out, key=lambda z: z["t1"])
