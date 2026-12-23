"""Bangun data dashboard monitoring riset (pemilik, 24 Nov 2026). Dijalankan workflow dashboard.yml (tiap 30 menit + setelah
rutinitas/saringan/laporan) -> _site/data.json + halaman docs/index.html -> GitHub Pages.
Sumber: riset/milestone.json (global), riset/<bot>/status.json, RAPOR.md, massal/{ringkas,riwayat,penantang}.json,
riset/harian/<bot>.md, riset/laporan/<bot>/, git log.
Pemakaian: python riset/dashboard/bangun.py <repo> <out_dir>"""
import datetime as dt, glob, json, os, re, shutil, subprocess, sys

REPO, OUT = os.path.abspath(sys.argv[1]), sys.argv[2]
WIB = dt.timezone(dt.timedelta(hours=7))
BOTS = ["xau", "fx", "crypto", "intraday"]
now = dt.datetime.now(WIB)


def baca_json(p, bawaan=None):
    try: return json.load(open(p))
    except Exception: return bawaan


def rapor(b):
    p = os.path.join(REPO, "riset", b, "RAPOR.md"); rows = []
    if not os.path.exists(p): return rows
    hdr = None
    for ln in open(p):
        if not ln.startswith("|") or set(ln.strip()) <= set("|-"): continue
        sel = [c.strip() for c in ln.strip().strip("|").split("|")]
        if hdr is None: hdr = sel; continue
        rows.append(dict(zip(hdr, sel)))
    return rows


def harian(b):
    p = os.path.join(REPO, "riset", "harian", f"{b}.md")
    if not os.path.exists(p): return None
    teks = open(p).read(); judul = teks.splitlines()[0].lstrip("# ").strip() if teks else ""
    langkah = [dict(judul=m.group(1).strip(), ok=m.group(2) == "OK", menit=float(m.group(3)))
               for m in re.finditer(r"^### (.+?) (OK|GAGAL) \(([\d.]+) mnt\)", teks, re.M)]
    return dict(judul=judul, langkah=langkah)


def laporan(b):
    fs = sorted(glob.glob(os.path.join(REPO, "riset", "laporan", b, "riset-*.md")))
    if not fs: return None
    f = fs[-1]; teks = open(f).read()
    return dict(file=os.path.basename(f), tanggal=re.search(r"(\d{4}-\d{2}-\d{2})", f).group(1), jumlah=len(fs),
                cuplikan=teks[:1500])


def aktivitas():
    try:
        out = subprocess.run(["git", "log", "-300", "--pretty=%ct\x1f%s\x1f%an"], cwd=REPO, capture_output=True, text=True).stdout
    except Exception:
        return []
    akt = []
    for ln in out.splitlines():
        try: t, s, a = ln.split("\x1f")
        except ValueError: continue
        if re.search(r"\bstate\b", s) and len(s) < 40: continue
        sl = s.lower()
        jenis = ("sesi" if "laporan riset" in sl or sl.startswith("riset") else "saringan" if "saringan" in sl
                 else "harian" if "rutinitas harian" in sl else "bot" if any(k in sl for k in ("bot", "gold", "fx", "sinyal")) else "lain")
        akt.append(dict(t=int(t), pesan=s[:140], jenis=jenis, oleh=a))
        if len(akt) >= 40: break
    return akt


M = baca_json(os.path.join(REPO, "riset", "milestone.json"), {})
mulai = dt.date.fromisoformat(M.get("mulai", "2026-11-24")); tenggat = dt.date.fromisoformat(M.get("tenggat", "2026-12-31"))
hari_total = (tenggat - mulai).days + 1; hari_lewat = min(max((now.date() - mulai).days + 1, 0), hari_total)
data = dict(dibangun=now.isoformat(timespec="seconds"), milestone=M,
            waktu=dict(mulai=mulai.isoformat(), tenggat=tenggat.isoformat(), hari_total=hari_total, hari_lewat=hari_lewat,
                       sisa=max((tenggat - now.date()).days, 0), persen=round(100 * hari_lewat / hari_total, 1)),
            bot={}, aktivitas=aktivitas())
tot_var = tot_pen = 0; persen = []
for b in BOTS:
    st = baca_json(os.path.join(REPO, "riset", b, "status.json"), {})
    for x in st.get("blocker", []):            # blocker dari sesi tanpa format lengkap tetap tampil benar
        x.setdefault("bot", b); x.setdefault("judul", x.get("teks", "Keputusan")); x.setdefault("detail", x.get("teks", "")); x.setdefault("id", "-")
    fol = os.path.join(REPO, "riset", b, "massal")
    ring = baca_json(os.path.join(fol, "ringkas.json")); riw = baca_json(os.path.join(fol, "riwayat.json"), [])
    pen = baca_json(os.path.join(fol, "penantang.json"), {})
    nv = sum(r.get("n_varian", 0) for r in riw) or (ring or {}).get("n_varian", 0)
    tot_var += nv; tot_pen += len(pen)
    # versi terbaik = penantang teratas (bila ada) selain juara; lolos T1,T3-T8 dari data penuh, T2/T9 dari status sesi
    terbaik = ((ring or {}).get("penantang") or [None])[0] or (ring or {}).get("juara")
    def lolos(v):
        s = (v or {}).get("semua") or {}
        l = dict(s.get("lolos") or {})
        l["T2"] = bool(st.get("t2")); l["T9"] = bool(st.get("t9"))
        l["T10"] = (st.get("skill") or {}).get("tahap", 0) >= 3        # SNR lulus tahap 2 = sedang di tahap 3
        l["T8"] = bool(l.get("T8")) and bool(st.get("revenge_susulan"))   # T8 mencakup revenge dan/atau susulan (pemilik 30 Nov)
        return {k: bool(l.get(k)) for k in [f"T{i}" for i in range(1, 11)]}
    lj, lt = lolos((ring or {}).get("juara")), lolos(terbaik)
    lj["T2"] = bool(st.get("t2_live", st.get("t2")))      # 22 Des 2026: T2 versi uji tidak otomatis berarti T2 bot live
    # versi milestone yang diukur sesi riset (replay penuh + WF, bukti di log bot) mengalahkan penantang malam bila lebih lengkap (3 Des 2026)
    vm = st.get("versi_milestone") or {}
    if vm.get("lolos"):
        lm = {k: bool(vm["lolos"].get(k)) for k in [f"T{i}" for i in range(1, 10)]}
        lm["T2"] = bool(st.get("t2")); lm["T9"] = lm["T9"] and bool(st.get("t9")); lm["T8"] = lm["T8"] and bool(st.get("revenge_susulan"))
        lm["T10"] = (st.get("skill") or {}).get("tahap", 0) >= 3
        # versi RESMI (ditetapkan sesi pemilik, 22 Des 2026) atau yang sudah DIAUDIT independen selalu dipakai (penantang malam bisa memakai lapis pasca-proses yang tidak live-konsisten)
        if vm.get("audit") or vm.get("resmi") or sum(lm.values()) > sum(lt.values()): lt = lm; terbaik = dict(nama=vm.get("nama"))
    # pemilik 3 Des 2026: milestone 2026 = T1-T9 WAJIB; T10 (skill SNR) = add-on, tidak dihitung ke progres
    WAJIB = [f"T{i}" for i in range(1, 10)]
    p = round(100 * sum(lt[k] for k in WAJIB) / 9, 1); persen.append(p)
    data["bot"][b] = dict(status=st, rapor=rapor(b), massal=ring, riwayat=riw, n_varian_total=nv, n_penantang=len(pen),
                          penantang_nama=list(pen)[-10:], harian=harian(b), laporan=laporan(b), lolos_juara=lj, lolos_terbaik=lt,
                          terbaik_nama=(terbaik or {}).get("nama"), persen=p)
awal = M.get("awal_lolos", {}); a0 = sum(awal.get(b, 0) for b in BOTS); n_now = sum(sum(v for k, v in data["bot"][b]["lolos_terbaik"].items() if k != "T10") for b in BOTS)
data["ringkas"] = dict(lolos=n_now, lolos_awal=a0, lolos_maks=9 * len(BOTS),
                       kemajuan=round(100 * max(n_now - a0, 0) / max(9 * len(BOTS) - a0, 1), 1),varian_total=tot_var, penantang_total=tot_pen, persen=round(sum(persen) / len(persen), 1) if persen else 0,
                       blocker_menunggu=sum(1 for b in BOTS for x in data["bot"][b]["status"].get("blocker", []) if x.get("status") == "menunggu")
                       + sum(1 for x in M.get("blocker", []) if x.get("status") == "menunggu"))
# ---- kurikulum skill: kecepatan & proyeksi (KURIKULUM_SKILL.md, 26 Nov 2026)
K = baca_json(os.path.join(REPO, "riset", "kurikulum.json"), {"skill": []})
data["kurikulum"] = K
hari_ini = now.date()
def hari(a, b): return (dt.date.fromisoformat(b) - dt.date.fromisoformat(a)).days
for b in BOTS:
    kur = data["bot"][b]["status"].get("kurikulum") or []; tgt = {x["no"]: x for x in K.get("skill", [])}; selesai = []
    for e in kur:
        t = tgt.get(e["no"], {}); th = t.get("target_hari", 14)
        if e.get("no") == 1: th = max(th, hari(e["mulai"], "2026-12-31")) if e.get("mulai") else th   # pengecualian SNR (T10)
        e["target_hari"] = th; e["nama"] = t.get("nama", e.get("kode"))
        if e.get("mulai"):
            e["batas"] = (dt.date.fromisoformat(e["mulai"]) + dt.timedelta(days=th)).isoformat()
            akhir = e.get("t2") or hari_ini.isoformat(); e["hari"] = max(hari(e["mulai"], akhir), 0)
            if e.get("t2"):
                e["kecepatan"] = round(th / max(e["hari"], 1), 2); selesai.append(e["hari"])
                e["label"] = "kilat" if e["kecepatan"] >= 2 else "cepat" if e["kecepatan"] >= 1.25 else "tepat waktu" if e["kecepatan"] >= 1 else "terlambat"
            elif e.get("status") in ("belajar",):
                e["label"] = "terlambat" if hari_ini.isoformat() > e["batas"] else "berjalan"
    # checkpoint: tanggal selesai tiap skill menurut TARGET DORONG vs ESTIMASI REALISTIS (dari kecepatan aktual)
    REAL_DEFAULT = 25                                   # hari/skill bila belum ada skill lulus (data SNR: tahap 2 > 2 minggu)
    real = max(round(sum(selesai) / len(selesai)), 7) if selesai else REAL_DEFAULT
    cur_d = cur_r = hari_ini; skor = 0.0; mulai_awal = None
    for e in kur:
        if e.get("mulai"): mulai_awal = min(mulai_awal or e["mulai"], e["mulai"])
        if e.get("t2") or e.get("status") == "ditutup":
            e["cp_dorong"] = e["cp_real"] = e.get("t2") or e.get("batas"); skor += 1; continue
        th = tgt.get(e["no"], {}).get("target_hari", 14)       # target dorong asli (SNR: 14 hari, bukan batas T10)
        if e.get("mulai"):
            m0 = dt.date.fromisoformat(e["mulai"])
            dorong = max(m0 + dt.timedelta(days=th), hari_ini); realistis = max(m0 + dt.timedelta(days=max(real, th)), hari_ini + dt.timedelta(days=3))
            skor += 0.4 if e.get("t1") else 0.1
        else:
            dorong = cur_d + dt.timedelta(days=th); realistis = cur_r + dt.timedelta(days=max(real, th))
        cur_d, cur_r = dorong, realistis
        e["cp_dorong"], e["cp_real"] = dorong.isoformat(), realistis.isoformat()
    minggu = max((hari_ini - dt.date.fromisoformat(mulai_awal)).days / 7, 1) if mulai_awal else None
    data["bot"][b]["checkpoint"] = dict(skor=round(skor, 2), total=len(kur), per_minggu=round(skor / minggu, 3) if minggu else 0,
                                        selesai_dorong=cur_d.isoformat(), selesai_real=cur_r.isoformat(), real_hari=real,
                                        dasar_real="rata-rata aktual bot" if selesai else f"perkiraan {REAL_DEFAULT} hari/skill (data SNR)")
    sisa = [e for e in kur if not e.get("t2") and e.get("status") != "ditutup"]
    rata = (sum(selesai) / len(selesai)) if selesai else None
    langkah = rata if rata else 14
    proy = hari_ini + dt.timedelta(days=round(langkah * len(sisa)))
    data["bot"][b]["kurikulum_ringkas"] = dict(lulus=len([e for e in kur if e.get("t2")]), total=len(kur), rata_hari=rata,
                                               proyeksi=proy.isoformat(), dasar="rata-rata aktual" if rata else "target 14 hari/skill",
                                               live=len([e for e in kur if e.get("t3")]))
P = baca_json(os.path.join(REPO, "riset", "publik.json"), {})   # konten web publik MyTradePro (pemilik 1 Des)
if P.get("berikut") and now.date() > dt.date.fromisoformat(P.get("tenggat", "2026-12-31")):      # ganti tahun otomatis (24 Des 2026): judul, tenggat, hitung mundur
    P.update(P["berikut"]); t1 = dt.date.fromisoformat(P["tenggat"]); t0 = dt.date(t1.year, 1, 1); n = (t1 - t0).days + 1; l = (now.date() - t0).days + 1
    data["waktu"] = dict(mulai=t0.isoformat(), tenggat=t1.isoformat(), hari_total=n, hari_lewat=min(l, n), sisa=max(n - l, 0), persen=round(100 * min(l, n) / n, 1))
data["publik"] = P
os.makedirs(OUT, exist_ok=True)
json.dump(data, open(os.path.join(OUT, "data.json"), "w"), ensure_ascii=False, default=str)
for f in glob.glob(os.path.join(REPO, "docs", "*")):
    if os.path.isfile(f) and not f.endswith("data.json"): shutil.copy(f, OUT)
print(f"data.json: {len(json.dumps(data, default=str)) // 1024} KB · progres {data['ringkas']['persen']}% · varian {tot_var}")
