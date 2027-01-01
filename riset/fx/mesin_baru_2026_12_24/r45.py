"""R45 posisi manajer aset & dana spekulatif terpisah (CFTC TFF, mingguan). Aturan: PRADAFTAR_R45.md. python r45.py unduh [uji] | hitung | (kosong = PILIH) | --uji VARIAN"""
import sys, io, zipfile, subprocess; from alat import *; from r12 import PAS; from r42 import tampil; from r36 import TUTUP, jalankan, K, MT
D0 = f"{FXD}/tff/"; U = "https://www.cftc.gov/files/dea/history/"; NM = dict(EUR="EURO FX - ", GBP="BRITISH POUND", AUD="AUSTRALIAN DOLLAR", JPY="JAPANESE YEN", CAD="CANADIAN DOLLAR", CHF="SWISS FRANC")
def unduh(uji=False):
    os.makedirs(D0, exist_ok=True)
    for f in ["fin_fut_txt_2006_2016.zip"] + ([f"fut_fin_txt_{y}.zip" for y in range(2017, 2027)] if uji else []):
        if not os.path.exists(D0 + f): subprocess.run(["curl", "-sSL", "-m", "120", "--retry", "2", "-A", "Mozilla/5.0", U + f, "-o", D0 + f])
@functools.lru_cache(None)
def data():
    """{AM, LM}: posisi bersih / open interest per Selasa"""
    L = []
    for f in sorted(glob.glob(D0 + "f*.zip")):
        z = zipfile.ZipFile(f); L.append(pd.read_csv(io.BytesIO(z.read(z.namelist()[0])), low_memory=False))
    d = pd.concat(L); d = d[d.Market_and_Exchange_Names.str.contains("CHICAGO MERC")]; O = {"AM": {}, "LM": {}}
    for m, n in NM.items():
        x = d[d.Market_and_Exchange_Names.str.startswith(n)]; x = x.set_index(pd.to_datetime(x["Report_Date_as_YYYY-MM-DD"].astype(str).str.strip(), format="mixed")).sort_index(); x = x[~x.index.duplicated()]
        for k, c in (("AM", "Asset_Mgr"), ("LM", "Lev_Money")): O[k][m] = (pd.to_numeric(x[c + "_Positions_Long_All"]) - pd.to_numeric(x[c + "_Positions_Short_All"])) / pd.to_numeric(x.Open_Interest_All)
    return {k: pd.DataFrame(v).sort_index() for k, v in O.items()}
def rank(k, n): x = data()[k]; return (x - x.shift(n)).rolling(156, min_periods=52).rank(pct=True)
def arah(kel, n):
    """{Selasa minggu berikutnya: [(pasangan, arah)]}: A ikut manajer aset; B manajer aset berlawanan dengan dana spekulatif; C (pembanding) ikut dana spekulatif"""
    r = {"A": lambda: rank("AM", n), "C": lambda: rank("LM", n), "B": lambda: ((rank("AM", n) - rank("LM", n)) / 2 + .5)}[kel](); O = {}
    for t, g in r.iterrows():
        if any(a <= str(t.date()) <= b for a, b in TUTUP): continue
        s = int((t + pd.Timedelta(days=(1 - t.weekday()) if t.weekday() else 1)).timestamp()) // HARI + 7
        L = [(PAS[m], (1 if g[m] >= .7 else -1) * K[m]) for m in MT if np.isfinite(g[m]) and (g[m] >= .7 or g[m] <= .3)]
        if L: O[s] = L
    return O
VAR = {f"{k} {n} {h}": (k, n, h) for k in "AB" for n in (13, 4) for h in "HM"}; BANDING = {"PEMBANDING dana spek 13 H": ("C", 13, "H"), "PEMBANDING dana spek 4 H": ("C", 4, "H")}
if __name__ == "__main__":
    a, b = TS("2008-01-01"), PILIH[1]
    if "unduh" in sys.argv: unduh("uji" in sys.argv); sys.exit()
    if "hitung" in sys.argv:
        x = data()["AM"]; print(x.shape, x.index[0].date(), x.index[-1].date(), "kosong", x.isna().sum().to_dict(), "jarak maks hari", x.index.to_series().diff().dt.days.max()); print("rata |AM| bersih", x.abs().mean().round(2).to_dict())
        for k in "AB":
            for n in (13, 4): s = pd.Series({t: len(L) for t, L in arah(k, n).items() if a <= t * HARI < b}); print(k, n, "minggu/thn", s.groupby(pd.to_datetime(s.index, unit="D").year).size().to_dict(), "pasangan rata", round(s.mean(), 1))
        sys.exit()
    u = sys.argv[sys.argv.index("--uji") + 1] if "--uji" in sys.argv else None
    if u: a, b = UJI
    for nm, (k, n, h) in ({u: VAR[u]} if u else {**VAR, **BANDING}).items(): tampil(nm, jalankan(arah(k, n), h, a, b), a, b, bool(u))
