"""R16 lelang obligasi AS -> USD. Aturan & gerbang: PRADAFTAR_R16.md. python r16.py [jadwal | --uji VARIAN]"""
import sys, subprocess, collections; from alat import *; from r11 import geser, gabung, pf
PP = [("USDJPY", 1), ("USDCHF", 1), ("EURUSD", -1)]; F = f"{FXD}/sumber/lelang.json"
URL = "https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/od/auctions_query?filter=auction_date:gte:2005-10-01,auction_date:lte:2026-12-31,security_type:in:(Note,Bond)&fields=auction_date,announcemt_date,issue_date,security_term,security_type,reopening,inflation_index_security,floating_rate,offering_amt,closing_time_comp,bid_to_cover_ratio,high_yield&page[size]=10000"
def ny(d, hm): return int(pd.Timestamp(f"{d} {hm}", tz="America/New_York").timestamp())
def tenor(s): a = s.split(); return int(a[0].split("-")[0]) + (len(a) > 1)
def jadwal():
    if not os.path.exists(F): subprocess.run(["curl", "-s", "-g", "-m", "180", URL, "-o", F])
    R = [r for r in json.load(open(F))["data"] if r["inflation_index_security"] != "Yes" and r["floating_rate"] != "Yes"]; R.sort(key=lambda r: r["auction_date"]); hist = collections.defaultdict(list); H = {}
    for r in R:
        n = tenor(r["security_term"]); h = hist[n]
        try: q = float(r["bid_to_cover_ratio"])
        except (TypeError, ValueError): q = np.nan
        z = (q - np.mean(h[-6:])) / np.std(h[-12:], ddof=1) if len(h) >= 6 and np.isfinite(q) else np.nan
        if np.isfinite(q): h.append(q)
        if r["announcemt_date"] >= r["auction_date"]: continue
        c = r["closing_time_comp"]; T = ny(r["auction_date"], c if c and c != "null" else "13:00"); e = H.setdefault(r["auction_date"], dict(d=r["auction_date"], T=T, um=r["announcemt_date"], n=[], z=[]))
        e["T"] = max(e["T"], T); e["um"] = max(e["um"], r["announcemt_date"]); e["n"].append(n); e["z"].append(z)
    return [H[k] for k in sorted(H)]
def satu(ts0, arah, k, ts1):
    if ts1 <= ts0: return None
    return gabung([z for z in (trade(P(p), ts0, arah * s, k * P(p).D.atr0.get(ts0 // HARI, np.nan), ts1) for p, s in PP) if z])
def dagang(kel, v, a, b, J=None):
    J = J or jadwal(); J = [e for e in J if a <= e["T"] < b]; T = []
    if kel == "C":
        G = []
        for e in J:
            if G and (pd.Timestamp(e["d"]) - pd.Timestamp(G[-1]["d"])).days <= 3: G[-1] = e
            else: G.append(e)
        for e in G:
            t0 = max(geser(e["T"], -24 * v), TS(e["um"]) + HARI)
            if e["T"] - t0 >= HARI: T.append(satu(t0, 1, 1.5, e["T"]))
            T.append(satu(e["T"] + 300, -1, 1.5, geser(e["T"] + 300, 24 * v)))
        return [z for z in T if z]
    for e in J:
        t, tutup = e["T"], ny(e["d"], "16:55")
        if kel == "A": jam, pj = v; z = satu(geser(t, -jam), 1, .5, t) if not pj or max(e["n"]) >= 7 else None
        if kel == "B": jam, pj = v; z = satu(t + 300, -1, .5, geser(t + 300, jam) if jam else tutup) if not pj or max(e["n"]) >= 7 else None
        if kel == "D":
            jam, u = v; q = np.nanmean(e["z"]) if np.isfinite(e["z"]).any() else np.nan
            z = satu(t + 600, -int(np.sign(q)), .5, geser(t + 600, jam) if jam else tutup) if abs(q) >= u and q != 0 else None
        if z: T.append(z)
    return T
def kontrol(a, b, J):
    """hari kerja tanpa lelang, T = 13:00 New York"""
    L = {e["d"] for e in J}; D = [str(d.date()) for d in pd.bdate_range(pd.to_datetime(a, unit="s"), pd.to_datetime(b, unit="s")) if str(d.date()) not in L]; return [dict(d=d, T=ny(d, "13:00"), um=d, n=[10], z=[np.nan]) for d in D]
VAR = {"A utama": ("A", (4, 0)), "A 20 jam": ("A", (20, 0)), "A >=7thn": ("A", (4, 1)), "B utama": ("B", (0, 0)), "B 24 jam": ("B", (24, 0)), "B >=7thn": ("B", (0, 1)),
       "C N5": ("C", 5), "C N3": ("C", 3), "C N2": ("C", 2), "D z0,5": ("D", (0, .5)), "D 24 jam": ("D", (24, .5)), "D z0": ("D", (0, 0.))}
if __name__ == "__main__":
    J = jadwal()
    if "jadwal" in sys.argv: print(len(J), {y: (sum(e["d"][:4] == str(y) for e in J), sum(e["d"][:4] == str(y) and np.isfinite(e["z"]).any() for e in J)) for y in range(2006, 2027)}); sys.exit()
    if "--uji" in sys.argv: v = sys.argv[sys.argv.index("--uji") + 1]; T = dagang(*VAR[v], *UJI, J); lapor(v, T, True); print("PF", round(pf(T), 3), round(pf(T, "rs"), 3)); sys.exit()
    K = kontrol(*PILIH, J)
    for nm, v in VAR.items():
        T = dagang(*v, *PILIH, J); s = lapor(nm, T); g = np.mean([z["r"] + z["b"] for z in T]); k = ""
        if nm in ("A utama", "A 20 jam", "B utama", "B 24 jam"): q = dagang(*v, *PILIH, K); k = f" · kontrol {np.mean([z['r'] for z in q]):+.3f}R (n {len(q)})"
        print(f"    PF {pf(T):.3f} stres {pf(T, 'rs'):.3f} kotor {g:+.3f}R avg stres {np.mean([z['rs'] for z in T]):+.3f} · {len(T) / 11:.0f}/thn{k}")
