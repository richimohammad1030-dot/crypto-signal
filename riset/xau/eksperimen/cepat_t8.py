"""Versi numba dari pipa T1-T8: jeda bayangan -> kunci-ytd -> monitor PF 365 h -> statistik target per jendela. Setara inti.nilai (diuji)."""
import numpy as np
try: import numba as nb
except ImportError:                                   # GitHub Actions tanpa numba: jalan murni Python (lebih lambat, hasil sama)
    class nb:
        boolean = bool
        @staticmethod
        def njit(*a, **k): return lambda f: f
DAY = 86400.0
@nb.njit(cache=True)
def pipa(t0, t1, r, y0, y1, k_jeda, R0, L, wlo, mon, nmin):
    """t0 terurut naik. Return bobot akhir tiap trade (0 = dilewati). y0/y1 = tahun WIB t0/t1. L dalam % pada risiko dasar 0,5%."""
    n = len(r); w = np.zeros(n); o = np.argsort(t1); p = 0; ytd = np.zeros(80); run = 0; jeda = False; ambil = np.zeros(n, nb.boolean)
    cp = np.zeros(n + 1); cn = np.zeros(n + 1); ct = np.zeros(n); m = 0; lo = 0
    for i in range(n):
        while p < n and t1[o[p]] <= t0[i]:
            j = o[p]; p += 1
            if j >= i: continue
            if ambil[j]:
                q = r[j] * w[j]; ytd[y1[j] - 1990] += q * 0.5
                if r[j] < 0: run += 1
                else: run = 0; jeda = False
                if k_jeda > 0 and run >= k_jeda: jeda = True
                cp[m + 1] = cp[m] + max(q, 0); cn[m + 1] = cn[m] + max(-q, 0); ct[m] = t1[j]; m += 1
            elif jeda and r[j] > 0: jeda = False          # bayangan menang -> boleh coba lagi; runtun nyata TIDAK direset
        if jeda: continue
        x = R0 / 0.5 * (1.0 if ytd[y0[i] - 1990] < L else wlo)
        if x <= 0: continue
        if mon:
            while lo < m and ct[lo] < t0[i] - 365 * DAY: lo += 1
            if m - lo >= nmin:
                a = cp[m] - cp[lo]; b = cn[m] - cn[lo]
                if b > 0 and a / b < 1.0: x *= 0.5
        ambil[i] = True; w[i] = x
    return w
@nb.njit(cache=True)
def stat(t0, t1, r, y1, a, b, risk, ot):
    """ot = urutan t1. Return n, pf, wr, %/thn, DD%, runtun, mgg, n_minus, minus_terkecil(%), ddR"""
    n = 0; g = 0.0; l = 0.0; wi = 0; e = 1.0; pk = 1.0; dd = 0.0; cur = 0; best = 0; th = np.zeros(80); ada = np.zeros(80); s = 0.0; f = 1e18; z = 0.0
    for j in ot:
        if r[j] == 0.0 or t0[j] < a or t0[j] >= b: continue
        x = r[j]; n += 1; s += x; th[y1[j] - 1990] += x; ada[y1[j] - 1990] = 1
        if x > 0: g += x; wi += 1; cur = 0
        else: l -= x; cur += 1; best = max(best, cur)
        e *= 1 + risk / 100 * x; pk = max(pk, e); dd = max(dd, 1 - e / pk); f = min(f, t0[j]); z = max(z, t1[j])
    if n < 10: return np.array([0, 0, 0, -99, 99, 99, 0, 99, -99.0])
    lama = max((z - f) / (365.25 * DAY), 0.25); nm = 0; mn = 1e9
    for q in range(80):
        if ada[q]:
            mn = min(mn, th[q] * risk)
            if th[q] < 0: nm += 1
    return np.array([n, g / l if l > 0 else 99, wi / n, s / lama * risk, dd * 100, best, n / (lama * 52.18), nm, mn])
def lolos(s, mgg=3.0): return (s[7] == 0, s[1] > 1.10, s[2] >= .40, s[3] >= 10.0, s[4] <= 20.0, s[5] <= 10, s[6] >= mgg)
