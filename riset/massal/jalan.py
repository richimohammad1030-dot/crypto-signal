"""Jalankan saringan massal satu bot: python riset/massal/jalan.py <bot> <data_dir> [menit_maks] [--semua]
Keluarga yang sudah diuji < 7 hari dilewati (kecuali --semua); juara & penantang lama selalu dinilai ulang di data terbaru.
Keluaran: riset/<bot>/massal/{hasil-TGL.md, terbaru.md, penantang.json, sudah.json} + /tmp/saringan_<bot>.txt (ringkasan Telegram)."""
import datetime as dt, importlib, importlib.util, json, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
import inti

bot, data_dir = sys.argv[1], sys.argv[2]
menit = float(sys.argv[3]) if len(sys.argv) > 3 and not sys.argv[3].startswith("--") else 90
semua = "--semua" in sys.argv
B = importlib.import_module(bot)
# Keluarga usulan sesi riset (pemilik, 26 Nov 2026): sesi bot hanya boleh menulis riset/<bot>/, jadi bank ini otomatis
# memuat riset/<bot>/massal/keluarga_usulan.py — setiap fungsi bernama <KODE><3 digit>_... = satu keluarga baru.
import re as _re
_p = os.path.join(REPO, "riset", bot, "massal", "keluarga_usulan.py")
if os.path.exists(_p):
    try:
        _spec = importlib.util.spec_from_file_location(f"usulan_{bot}", _p); _u = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_u)
        _ada = {k.__name__ for k in B.KELUARGA}
        B.KELUARGA = list(B.KELUARGA) + [f for n, f in sorted(vars(_u).items()) if callable(f) and _re.match(r"^[A-Z]+\d{3}_", n) and n not in _ada]
        print("keluarga usulan:", [f.__name__ for f in B.KELUARGA if f.__name__ not in _ada])
    except Exception as e:
        print("⚠️ keluarga_usulan gagal dimuat:", e)
folder = os.path.join(REPO, "riset", bot, "massal"); os.makedirs(folder, exist_ok=True)
p_sudah = os.path.join(folder, "sudah.json")
sudah = json.load(open(p_sudah)) if os.path.exists(p_sudah) else {}
hari_ini = dt.datetime.now(inti.WIB).date()
t_mulai = time.time()

M = B.Mesin(*B.muat(data_dir))
(a_is, b_is), (a_o, b_o) = B.PERIODE
STRES = getattr(B, "STRES", 0.03)
T1M = getattr(B, "T1_MULAI", None)   # XAU: T1 milestone 2026 dihitung 2015+ (pemilik 3 Des 2026)
def nilai3(tr):
    tr_s = [dict(x, r=x["r"] - STRES) for x in tr]
    st = inti.nilai(tr_s, B.RISIKO, a_o, b_o, B.MINGGU_MIN, T1M), inti.nilai(tr_s, B.RISIKO, a_is, None, B.MINGGU_MIN, T1M)
    hasil = (inti.nilai(tr, B.RISIKO, a_is, b_is, B.MINGGU_MIN, T1M), inti.nilai(tr, B.RISIKO, a_o, b_o, B.MINGGU_MIN, T1M),
            inti.nilai(tr, B.RISIKO, a_is, None, B.MINGGU_MIN, T1M))
    if hasil[1] is not None and st[0] is not None: hasil[1]["stres"] = dict(pf=st[0]["pf"], minus=st[0]["minus"], rthn=st[0]["rthn"])
    if hasil[2] is not None and st[1] is not None: hasil[2]["stres"] = dict(pf=st[1]["pf"], minus=st[1]["minus"], persen=st[1]["persen"])
    return hasil
nj, tj = B.juara(M); juara = (nj, *nilai3(tj))
hasil, habis = [], False
galat = []                     # keluarga yang gagal malam ini -> dicatat di terbaru.md & dilaporkan pengawas
simpan = {}                    # (t1, r) tiap varian -> uji signifikansi otomatis penantang teratas (29/30 Nov 2026)
for kel in B.KELUARGA:
    kid = kel.__name__
    acak = "ACAK" in kid          # keluarga pencarian acak (29 Nov 2026): selalu jalan, benih = tanggal -> varian baru tiap malam
    if not semua and not acak and kid in sudah and (hari_ini - dt.date.fromisoformat(sudah[kid])).days < 7:
        continue
    n0 = len(hasil)
    if acak: M.benih = int(dt.datetime.now(dt.timezone.utc).strftime("%Y%m%d%H"))   # 2 putaran/hari -> varian berbeda
    try:
        for nama, tr in kel(M):
            hasil.append((nama, *nilai3(tr)))
            simpan[nama] = [(int(x["t1"]), float(x["r"])) for x in tr]
            if time.time() - t_mulai > menit * 60: habis = True; break
    except Exception as e:         # satu keluarga gagal tidak menghentikan saringan malam (pengawas 30 Nov 2026)
        import traceback; traceback.print_exc()
        galat.append(f"{kid}: {type(e).__name__}: {e}"); print(f"⚠️ {kid} GAGAL: {e}")
        continue
    if habis:
        print(f"Waktu habis di {kid} ({len(hasil) - n0} varian); sisanya malam berikutnya"); break
    sudah[kid] = hari_ini.isoformat(); print(f"{kid}: {len(hasil) - n0} varian")
json.dump(sudah, open(p_sudah, "w"), indent=1)
ring, pen = inti.tulis(bot, folder, hasil, juara, B.PERIODE,
                       f"Durasi {(time.time() - t_mulai) / 60:.1f} mnt. Keluarga baru/kedaluwarsa saja (lihat sudah.json).")
# ---- uji signifikansi OTOMATIS (pengawas 30 Nov 2026): 5 penantang teratas malam ini vs juara (bootstrap blok bulanan) ----
try:
    sys.path.insert(0, os.path.join(REPO, "riset")); import signifikansi as SG
    pj = json.load(open(os.path.join(folder, "penantang.json"))) if os.path.exists(os.path.join(folder, "penantang.json")) else {}
    calon = [h[0] for h in hasil if h[0] in pj and pj[h[0]].get("sejak") == hari_ini.isoformat() and h[0] in simpan]
    calon = sorted(calon, key=lambda n: -(pj[n].get("is_") or 0))[:5]
    jt = [(int(x["t1"]), float(x["r"])) for x in tj]; oos0 = int(dt.datetime.fromisoformat(B.PERIODE[1][0]).replace(tzinfo=dt.timezone.utc).timestamp())
    sig = {}
    for n in calon:
        a = SG.banding(jt, simpan[n], sims=2000); b = SG.banding(jt, simpan[n], mulai=oos0, sims=2000)
        sig[n] = dict(tanggal=hari_ini.isoformat(), P_semua=round(a["P_rasio_lebih_baik"], 3), P_oos=round(b["P_rasio_lebih_baik"], 3),
                      siap=a["P_rasio_lebih_baik"] >= 0.9 and b["P_rasio_lebih_baik"] >= 0.7)
    ps = os.path.join(folder, "signifikansi.json"); lama_s = json.load(open(ps)) if os.path.exists(ps) else {}
    lama_s.update(sig); json.dump(lama_s, open(ps, "w"), indent=1, ensure_ascii=False)
    siap = [n for n, v in sig.items() if v["siap"]]
    if sig:
        ring += "\n🧪 Uji signifikansi otomatis (P rasio semua / OOS): " + "; ".join(f"{n[:60]} {v['P_semua']:.2f}/{v['P_oos']:.2f}" for n, v in sig.items())
    if siap:
        ring += f"\n✅ {len(siap)} penantang P ≥ 0,90 → SIAP walk-forward & bayangan di sesi berikutnya"
except Exception as e:
    ring += f"\n⚠️ uji signifikansi otomatis gagal: {e}"
if galat:
    ring += "\n⚠️ Keluarga GAGAL: " + "; ".join(galat)
    with open(os.path.join(folder, "terbaru.md"), "a", encoding="utf-8") as f: f.write("\n\nKeluarga GAGAL malam ini: " + "; ".join(galat) + "\n")
open(f"/tmp/saringan_{bot}.txt", "w").write(ring)
print(ring)
