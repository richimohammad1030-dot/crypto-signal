"""Baca keputusan owner dari Ruang Owner (Supabase, tabel owner_keputusan).

Pakai:  python riset/keputusan_owner.py            -> tampilkan keputusan yang BELUM diproses
        python riset/keputusan_owner.py --tandai 3 7  -> tandai id 3 dan 7 sudah ditindaklanjuti
Butuh env BOT_PUSH_TOKEN. Tanpa token: baca lewat Supabase MCP (project nhbyarsjourxjxtigmrb):
  select * from owner_keputusan where not ditindaklanjuti order by created_at;
blocker_id berformat "<bot>:<id blocker>" sesuai riset/<bot>/status.json -> blocker[].id (bot 'semua' = milestone.json).
"""
import json, os, sys, urllib.request
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from web import SUPA_URL, SUPA_KEY


def rpc(fn, body):
    req = urllib.request.Request(f"{SUPA_URL}/rest/v1/rpc/{fn}", data=json.dumps(body).encode(), method="POST",
                                 headers={"apikey": SUPA_KEY, "Authorization": f"Bearer {SUPA_KEY}", "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.load(r)


if __name__ == "__main__":
    tok = os.environ.get("BOT_PUSH_TOKEN")
    if not tok:
        sys.exit("BOT_PUSH_TOKEN tidak ada; baca lewat Supabase MCP (lihat docstring).")
    if "--tandai" in sys.argv:
        ids = [int(x) for x in sys.argv[sys.argv.index("--tandai") + 1:]]
        print("ditandai:", rpc("owner_keputusan_tandai", {"p_token": tok, "p_ids": ids}))
    else:
        rows = [r for r in rpc("owner_keputusan_ambil", {"p_token": tok}) if not r["ditindaklanjuti"]]
        for r in rows:
            print(f"#{r['id']} {r['created_at'][:16]} [{r['blocker_id']}] {r['judul']} -> {r['keputusan'].upper()}"
                  + (f" | catatan: {r['catatan']}" if r.get("catatan") else ""))
        print(f"{len(rows)} keputusan belum diproses.")
