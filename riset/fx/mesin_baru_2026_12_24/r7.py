import sys, pickle; from alat import *
import lightgbm as lgb, warnings; warnings.filterwarnings("ignore")
KEP = ((0, 7), (7, 13), (13, 20)); FITUR = f"{FXD}/r7_fitur.pkl"
def gotobi():
    import jpholiday, datetime as dt; S = set(); tt = lambda d: d.weekday() > 4 or jpholiday.is_holiday(d) or (d.month, d.day) in ((12, 31), (1, 2), (1, 3))
    for y in range(2005, 2027):
        for m in range(1, 13):
            for g in (5, 10, 15, 20, 25, 30):
                try: d = dt.date(y, m, g)
                except ValueError: continue
                while tt(d): d -= dt.timedelta(1)
                S.add((d - dt.date(1970, 1, 1)).days)
    return S
def fitur():
    GT = gotobi(); L = []
    for p in SEMUA:
        x = P(p); D = x.D; idx = D.index.values; at = D.atr0.values; lc = np.log(D.c.values); n = len(idx); G = .5 if p.endswith("JPY") else .01
        def px(ts): i = x.i(ts); ok = (i < len(x.t)) & (x.t[np.minimum(i, len(x.t) - 1)] - ts <= 1800); return np.where(ok, x.o[np.minimum(i, len(x.t) - 1)], np.nan)
        H = {h: px(idx * HARI + h * 3600) for h in (0, 4, 6, 7, 10, 12, 13, 20)}; a = at / H[0]; hi = {k: D.h.shift().rolling(k).max().values for k in (5, 20, 60)}; lo = {k: D.l.shift().rolling(k).min().values for k in (5, 20, 60)}
        def back(k): r = np.full(n, np.nan); r[k:] = lc[k - 1:-1] if k == 0 else r[k:]; return r
        lag = lambda k: np.r_[np.full(k, np.nan), lc[:-k]]                                    # log tutup k hari sebelumnya
        for s, (h0, h1) in enumerate(KEP):
            e = H[h0]; le = np.log(e); f = dict(sesi=np.full(n, s), jam1=(le - np.log(px(idx * HARI + (h0 - 1) * 3600))) / a if h0 else np.nan * a, jam3=(le - np.log(px(idx * HARI + (h0 - 3) * 3600))) / a if h0 else np.nan * a,
                sesi_lalu=((le - np.log(H[{7: 0, 13: 7}[h0]])) / a if h0 else (np.r_[np.nan, np.log(D.c.values[:-1] / H[13][:-1])]) / a))
            for k in (1, 2, 5, 20, 60, 250): f[f"r{k}"] = (le - lag(k)) / a / k ** .5
            for k in (5, 20, 60): f[f"pos{k}"] = (e - lo[k]) / (hi[k] - lo[k])
            f["vol"] = at / pd.Series(at).rolling(60).mean().values; f["bulat"] = (e / G - np.round(e / G)) * G / at; f["hari"] = (idx + 3) % 7; f["tgl"] = pd.to_datetime(idx, unit="D").day.values; f["got"] = np.array([i in GT for i in idx]).astype(int)
            q = pd.DataFrame(f); q["p"] = p; q["d"] = idx; q["ts0"] = idx * HARI + h0 * 3600; q["ts1"] = idx * HARI + h1 * 3600; q["at"] = at; q["y"] = (H[h1] - e) / at; q["biaya"] = np.array([x.biaya(t) for t in q.ts0]) / at; q["rusak"] = D.rusak.fillna(0).values; L.append(q)
    Q = pd.concat(L, ignore_index=True)
    for k in (1, 5, 20):                                                                       # kekuatan mata uang pada saat keputusan
        v = Q[f"r{k}"]; B = pd.concat([pd.DataFrame(dict(ts=Q.ts0, m=Q.p.str[:3], v=v)), pd.DataFrame(dict(ts=Q.ts0, m=Q.p.str[3:], v=-v))]).groupby(["ts", "m"]).v.mean()
        Q[f"kb{k}"] = B.reindex(pd.MultiIndex.from_arrays([Q.ts0, Q.p.str[:3]])).values; Q[f"kq{k}"] = B.reindex(pd.MultiIndex.from_arrays([Q.ts0, Q.p.str[3:]])).values
    Q["mb"] = Q.p.str[:3].map({m: i for i, m in enumerate(MU)}); Q["mq"] = Q.p.str[3:].map({m: i for i, m in enumerate(MU)}); Q.to_pickle(FITUR); return Q
ARAH = ["jam1", "jam3", "sesi_lalu"] + [f"r{k}" for k in (1, 2, 5, 20, 60, 250)] + ["bulat"]; NET = ["sesi", "vol", "hari", "tgl", "got"]; POS = ["pos5", "pos20", "pos60"]
def cermin(Q):
    R = Q.copy(); R[ARAH] = -Q[ARAH]; R[POS] = 1 - Q[POS]; R["mb"], R["mq"] = Q.mq, Q.mb
    for k in (1, 5, 20): R[f"kb{k}"], R[f"kq{k}"] = Q[f"kq{k}"], Q[f"kb{k}"]
    R["y"] = -Q.y; return R
X = ARAH + NET + POS + ["mb", "mq"] + [f"k{s}{k}" for s in "bq" for k in (1, 5, 20)]
def latih():
    Q = fitur(); Q = Q[np.isfinite(Q.y) & np.isfinite(Q["at"]) & (Q.rusak == 0)].copy(); Q["yy"] = Q.y.clip(-2, 2); th = pd.to_datetime(Q.ts0, unit="s").dt.year.values; Q["pred"] = np.nan
    for Y in range(2010, 2027):
        A = Q[th < Y]; R = cermin(A); R["yy"] = -A.yy; Z = pd.concat([A, R])
        m = lgb.LGBMRegressor(n_estimators=400, learning_rate=.02, num_leaves=15, min_child_samples=2000, colsample_bytree=.5, reg_lambda=10, random_state=1, n_jobs=2, verbose=-1); m.fit(Z[X], Z.yy, categorical_feature=["mb", "mq", "sesi"])
        k = th == Y; B = Q[k]; Q.loc[k, "pred"] = (m.predict(B[X]) - m.predict(cermin(B)[X])) / 2; print(Y, len(A), end=" ", flush=True)
    Q.to_pickle(f"{FXD}/r7_pred.pkl"); print(); return Q
def dagang(Q, kali=1.5, maks=4):
    T = []; W = Q[np.isfinite(Q.pred) & Q.p.isin(CENT) & (Q.pred.abs() > kali * Q.biaya)].copy(); W["kuat"] = W.pred.abs() - W.biaya
    W = W.sort_values(["ts0", "kuat"], ascending=[True, False]).groupby("ts0").head(maks)
    for z in W.itertuples():
        y = trade(P(z.p), int(z.ts0), int(np.sign(z.pred)), z.at, int(z.ts1))
        if y: T.append(y)
    return T
if __name__ == "__main__":
    uji = "--uji" in sys.argv; import os; Q = pd.read_pickle(f"{FXD}/r7_pred.pkl") if os.path.exists(f"{FXD}/r7_pred.pkl") else latih()
    th = pd.to_datetime(Q.ts0, unit="s").dt.year; k = (th >= 2010) & ((th >= 2017) if uji else (th <= 2016)); print("korelasi prediksi-hasil", round(float(np.corrcoef(Q.pred[k], Q.yy[k])[0, 1]), 4), "n", int(k.sum()))
    for kl in (1.5, 1.0, 2.0):
        T = dagang(Q, kl); lapor(f"R7 belajar x{kl}", T, uji)
        if kl == 1.5: pickle.dump(T, open(f"{FXD}/R7.pkl", "wb"))
