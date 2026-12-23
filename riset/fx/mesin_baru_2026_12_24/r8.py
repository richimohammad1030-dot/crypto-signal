import sys, os, pickle, r7; from alat import *; from r7 import *
def makro(Q):
    d = pd.date_range("2003-01-01", "2026-12-31"); M = pd.DataFrame(index=d); N = []
    for s in ("VIXCLS", "DGS2", "DGS10", "DCOILWTICO"):
        f = pd.read_csv(f"{FXD}/{s}.csv", index_col=0, parse_dates=True, na_values=".").iloc[:, 0].reindex(d).ffill(); z = (f - f.rolling(365).mean()) / f.rolling(365).std()
        for nm, v in ((s + "_z", z), (s + "_1", f.diff(1)), (s + "_5", f.diff(5))): M[nm] = v.shift(2); N.append(nm)
    k = pd.to_datetime(Q.d * HARI, unit="s"); return pd.concat([Q, M.reindex(k).set_index(Q.index)], axis=1), N
def siap():
    r7.KEP = ((0, 13), (7, 13)); r7.FITUR = f"{FXD}/r8_fitur.pkl"; return r7.fitur()
def latih2(Q, extra, out, benih=5):
    Q = Q[np.isfinite(Q.y) & np.isfinite(Q["at"]) & (Q.rusak == 0)].copy(); Q["yy"] = Q.y.clip(-2.5, 2.5); th = pd.to_datetime(Q.ts0, unit="s").dt.year.values; Q["pred"] = np.nan; K = X + extra
    for Y in range(2010, 2027):
        A = Q[th < Y]; R = cermin(A); R["yy"] = -A.yy; Z = pd.concat([A, R]); k = th == Y; B = Q[k]; C = cermin(B); v = 0
        for s in range(benih):
            m = lgb.LGBMRegressor(n_estimators=400, learning_rate=.02, num_leaves=15, min_child_samples=2000, colsample_bytree=.5, subsample=.7, subsample_freq=1, reg_lambda=10, random_state=s, n_jobs=2, verbose=-1); m.fit(Z[K], Z.yy, categorical_feature=["mb", "mq", "sesi"]); v = v + (m.predict(B[K]) - m.predict(C[K])) / 2 / benih
        Q.loc[k, "pred"] = v; print(Y, end=" ", flush=True)
    print(); Q.to_pickle(out); return Q
if __name__ == "__main__":
    uji = "--uji" in sys.argv; nm = "R9" if "R9" in sys.argv else "R8"; out = f"{FXD}/{nm}_pred.pkl"
    if os.path.exists(out): Q = pd.read_pickle(out)
    else:
        Q = siap(); N = []
        if nm == "R9": Q, N = makro(Q)
        Q = latih2(Q, N, out)
    th = pd.to_datetime(Q.ts0, unit="s").dt.year; k = (th >= 2010) & ((th >= 2017) if uji else (th <= 2016)); print(nm, "korelasi", round(float(np.corrcoef(Q.pred[k], Q.yy[k])[0, 1]), 4))
    for kl in (1.5, 1.0, 2.0):
        T = dagang(Q, kl); lapor(f"{nm} x{kl}", T, uji)
        if kl == 1.5: pickle.dump(T, open(f"{FXD}/{nm}.pkl", "wb"))
