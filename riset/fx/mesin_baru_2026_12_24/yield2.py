"""Yield 2 tahun harian per mata uang (dipakai R10). muat() -> DataFrame: indeks hari kerja, kolom mata uang, persen; kosong bila macet > 5 hari kerja."""
import io, re, zipfile; from alat import *; S = f"{FXD}/sumber"
def _num(d, v): x = pd.Series(pd.to_numeric(pd.Series(list(v)), errors="coerce").values, pd.to_datetime(pd.Series(list(d)), errors="coerce", format="mixed").values); x = x[x.index.notna()].dropna(); return x[~x.index.duplicated()].sort_index()
def _baris(f, pola): return [m for m in (re.match(pola, b.strip()) for b in open(f, encoding="latin-1")) if m]
def usd(): f = pd.read_csv(f"{S}/us_DGS2.csv", na_values="."); return _num(f.iloc[:, 0], f.iloc[:, 1])
def eur(): m = _baris(f"{S}/de_2y.csv", r'"?(\d{4}-\d\d-\d\d)"?[,;]"?(-?[\d.]+)"?'); return _num([x[1] for x in m], [x[2] for x in m])
def jpy():
    L = [b.split(",") for b in open(f"{S}/jp_all.csv", encoding="latin-1")]; k = next(b for b in L if b[0].strip() == "Date"); j = [q.strip() for q in k].index("2Y"); L = [b for b in L if re.match(r"\d{4}/\d", b[0])]; return _num([b[0] for b in L], [b[j] for b in L])
def cad(): m = _baris(f"{S}/ca_2y.csv", r'"?(\d{4}-\d\d-\d\d)"?,"?(-?[\d.]+)"?'); return _num([x[1] for x in m], [x[2] for x in m])
def aud():
    f = pd.read_csv(f"{S}/au_2y.csv", header=None, encoding="latin-1", names=range(20)); j = next(c for c in f if f[c].astype(str).str.contains("2 year").any()); k = f[0].astype(str).str.match(r"\d\d?-\w{3}-\d{4}"); return _num(pd.to_datetime(f[0][k], format="%d-%b-%Y"), f[j][k])
def chf():
    m = _baris(f"{S}/ch_yield.csv", r'"?(\d{4}-\d\d-\d\d)"?;"?([^";]+)"?;"?(-?[\d.]+)"?'); m = [x for x in m if x[2] in ("2J", "2Y", "2J0")]; return _num([x[1] for x in m], [x[3] for x in m])
def gbp():
    z = zipfile.ZipFile(f"{S}/uk_kurva.zip"); o = []
    for n in sorted(z.namelist()):
        if not n.endswith(".xlsx") : continue
        x = pd.ExcelFile(io.BytesIO(z.read(n))); s = [q for q in x.sheet_names if "spot curve" in q.lower() and "short" not in q.lower()]
        if not s: continue
        f = x.parse(s[0], header=None); r = next(i for i in range(10) if (pd.to_numeric(f.iloc[i, 1:], errors="coerce") == 2).any()); j = int(np.flatnonzero((pd.to_numeric(f.iloc[r], errors="coerce") == 2).values)[0]); o.append(_num(f.iloc[r + 1:, 0], f.iloc[r + 1:, j]))
    x = pd.concat(o); return x[~x.index.duplicated()].sort_index()
def muat():
    c = f"{FXD}/yield2.pkl"
    if os.path.exists(c): return pd.read_pickle(c)
    hk = pd.bdate_range("2004-01-01", "2026-12-23"); Y = {}
    for m, f in dict(USD=usd, EUR=eur, JPY=jpy, GBP=gbp, CAD=cad, AUD=aud, CHF=chf).items():
        try: x = f(); Y[m] = x.reindex(hk).ffill(limit=5); print(m, len(x), x.index[0].date(), x.index[-1].date(), "| isi/thn 2006,2010,2016,2022:", [int((x.index.year == q).sum()) for q in (2006, 2010, 2016, 2022)], "nilai akhir", x.iloc[-1])
        except Exception as e: print(m, "GAGAL", repr(e)[:150])
    Y = pd.DataFrame(Y); Y.to_pickle(c); return Y
if __name__ == "__main__": muat()
