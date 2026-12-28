"""Rencana 2027 (riset/rencana_2027.json) untuk sesi riset, hemat token (24 Des 2026).
  python riset/rencana.py xau                              -> target, cara, dan gerbang bulan & kuartal berjalan untuk XAU
  python riset/rencana.py xau --isi 02-T2 jalan "12/30 trade, +3,1R"   -> catat kemajuan (ditulis ke riset/xau/status.json -> rencana)
  python riset/rencana.py --md                             -> tulis ulang riset/MILESTONE_2027.md dari JSON
Status: belum | jalan | tercapai | selesai | gagal. Bot hanya boleh mengisi target/cara miliknya; milik 'semua' diisi chat project / direktur."""
import datetime as dt, json, os, sys

D = os.path.dirname(os.path.abspath(__file__)); BERKAS = os.path.join(D, "rencana_2027.json")
STATUS = ("belum", "jalan", "tercapai", "selesai", "gagal"); NAMA = dict(xau="XAU", fx="FX", crypto="Swing", intraday="Intraday", semua="Semua")


def baca(): return json.load(open(BERKAS, encoding="utf-8"))
def berkas_bot(b): return os.path.join(D, b, "status.json")


def kini(R, hari):
    """Bulan dan kuartal yang memuat `hari` (ISO). Sebelum 2027 = Januari/Q1."""
    hari = max(hari, "2027-01-01"); ada = lambda j: [p for p in R["periode"] if p["jenis"] == j and p["mulai"] <= hari <= p["selesai"]]
    return ada("bulan") + ada("kuartal")


def isi(bot, id_, status, hasil, hari):
    R = baca(); item = {x["id"]: x for p in R["periode"] for x in p["target"] + p["cara"]}
    if status not in STATUS: sys.exit(f"status harus salah satu dari {STATUS}")
    if id_ not in item: sys.exit(f"id {id_} tidak ada di rencana")
    if item[id_]["bot"] != bot: sys.exit(f"{id_} milik '{item[id_]['bot']}', bukan {bot}")
    f = berkas_bot(bot); raw = open(f, encoding="utf-8").read(); s = json.loads(raw)
    s.setdefault("rencana", {})[id_] = dict(status=status, hasil=hasil, tanggal=hari)
    baris = raw.split("\n"); ind = (len(baris[1]) - len(baris[1].lstrip())) if len(baris) > 1 else None
    open(f, "w", encoding="utf-8").write(json.dumps(s, ensure_ascii=False, indent=ind or None) + ("\n" if raw.endswith("\n") else ""))
    print("tercatat:", id_, status, hasil)


def tampil(bot, hari):
    R = baca(); catat = json.load(open(berkas_bot(bot), encoding="utf-8")).get("rencana", {})
    for c in R.get("catatan_sesi", []): print("!", c)
    S = R.get("standar") or {}
    if S: print("Standar:", " · ".join(f"{k} {n}" for k, n, _ in S["baru"]), "| Sisa 2026:", "; ".join(S["sisa"]), "| Pagar:", S["pagar"], "\n")
    aktif = {x["id"] for p in kini(R, hari) for x in p["target"] if x["bot"] in (bot, "semua")}
    for j in (R.get("peta") or {}).get("jalur", []):
        if aktif & set(j["target"]): print(f"Strategi {j['kode']} {j['nama']} [{' '.join(i for i in j['target'] if i in aktif)}]: " + " | ".join(j["langkah"]) + (f" | Cadangan: {j['cadangan']}" if j["cadangan"] else ""))
    print()
    for p in kini(R, hari):
        print(f"## {p['jenis'].upper()} {p['id']} ({p['mulai']} s.d. {p['selesai']}): {p['judul']}\n{p['sasaran']}")
        for jenis in ("target", "cara"):
            for x in p[jenis]:
                if x["bot"] not in (bot, "semua"): continue
                c = catat.get(x["id"], {}); print(f"- [{x['id']}] ({x['bot']}) {x['teks']}" + (f" · {x['catatan']}" if x.get("catatan") else "") + (f" · {x['kapan']}" if x.get("kapan") else "")
                                                  + f" → {c.get('status', x['status'])}" + (f": {c['hasil']}" if c.get("hasil") else ""))
        print("Keputusan pemilik:", p["gerbang"]); print()


def md():
    R = baca(); L = ["# MILESTONE 2027", "", f"Status: **{R['status']}** · diperbarui {R['diperbarui']}. Berkas ini DIBUAT OTOMATIS dari `rencana_2027.json` (`python riset/rencana.py --md`); jangan diubah tangan.",
                     "", "Definisi T1-T9 ada di `MILESTONE_2026.md`. Sesi riset cukup menjalankan `python riset/rencana.py <bot>`.", ""]
    S = R.get("standar") or {}
    if S: L += ["## Standar semester 1", S["sumber"], ""] + [f"- {k} · {n} ({d})" for k, n, d in S["baru"]] + ["", "Sisa 2026 yang masih dikejar: " + "; ".join(S["sisa"]) + ".", "", "Pagar: " + S["pagar"], ""]
    for p in R["periode"]:
        L += [f"## {p['id'] if p['jenis'] != 'bulan' else 'Bulan ' + p['id']} · {p['judul']}", f"{p['mulai']} s.d. {p['selesai']}. {p['sasaran']}", "", "Target:"]
        L += [f"- {NAMA[x['bot']]}: {x['teks']}" + (f" ({x['catatan']})" if x.get("catatan") else "") for x in p["target"]] + ["", "Cara:"]
        L += [f"- {NAMA[x['bot']]}: {x['teks']} ({x['kapan']})" for x in p["cara"]] + ["", f"Keputusan pemilik: {p['gerbang']}"] + ([f"Bila gagal: {p['cadangan']}"] if p.get("cadangan") else []) + [""]
    open(os.path.join(D, "MILESTONE_2027.md"), "w", encoding="utf-8").write("\n".join(L))
    if R.get("peta"):
        teks = {x["id"]: x["teks"] for p in R["periode"] for x in p["target"]}; L = ["# PETA STRATEGI SEMESTER 1 2027", "", "DIBUAT OTOMATIS dari `rencana_2027.json` -> `peta`. " + R["peta"]["_catatan"], ""]
        for j in R["peta"]["jalur"]:
            L += [f"## {j['kode']} · {j['nama']}", f"Kini: {j['kini']}", "", "Strategi:"] + [f"{n}. {x}" for n, x in enumerate(j["langkah"], 1)] + [""] + ([f"Cadangan: {j['cadangan']}"] if j["cadangan"] else []) + [f"Peluang: {j['peluang']}", "", "Target yang dipegang:"] + [f"- {i}: {teks[i]}" for i in j["target"]] + [""]
        open(os.path.join(D, "PETA_STRATEGI_2027.md"), "w", encoding="utf-8").write("\n".join(L))


if __name__ == "__main__":
    a = sys.argv[1:]; hari = (dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=7)).date().isoformat()
    if a[:1] == ["--md"]: md()
    elif not a or a[0] not in ("xau", "fx", "crypto", "intraday"): sys.exit(__doc__)
    elif a[1:2] == ["--isi"]: isi(a[0], a[2], a[3], a[4] if len(a) > 4 else "", hari)
    else: tampil(a[0], hari)
