#!/usr/bin/env bash
# Bangun web proyek ke folder _site (dipakai Cloudflare Pages: build command "bash web/build.sh", output "_site").
# Halaman riset = dashboard riset yang sudah ada (docs/index.html) + bilah navigasi ke web proyek.
set -euo pipefail
cd "$(dirname "$0")/.."
rm -rf _site && mkdir -p _site
cp web/*.html web/*.css web/*.js _site/
[ -f web/_headers ] && cp web/_headers _site/
BAR='<nav style="display:flex;gap:6px;flex-wrap:wrap;align-items:center;max-width:1120px;margin:0 auto;padding:12px 16px 0;font:600 14px/1 var(--f-teks)"><a href="index.html" style="color:var(--tinta);text-decoration:none;padding:8px 12px;border-radius:999px;background:var(--lantai)">← Proyek Bot</a><a href="sinyal.html" style="color:var(--tinta2);text-decoration:none;padding:8px 10px">Sinyal</a><a href="kinerja.html" style="color:var(--tinta2);text-decoration:none;padding:8px 10px">Kinerja</a><a href="changelog.html" style="color:var(--tinta2);text-decoration:none;padding:8px 10px">Changelog</a><a href="jurnal.html" style="color:var(--tinta2);text-decoration:none;padding:8px 10px">Jurnal</a></nav>'
python3 - "$BAR" <<'EOF'
import sys
s = open("docs/index.html", encoding="utf-8").read()
s = s.replace("<body>", "<body>\n" + sys.argv[1], 1)
open("_site/riset.html", "w", encoding="utf-8").write(s)
EOF
echo "Web dibangun: $(ls _site | tr '\n' ' ')"
