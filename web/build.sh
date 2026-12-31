#!/usr/bin/env bash
# Bangun web proyek ke folder _site (dipakai Cloudflare Pages: build command "bash web/build.sh", output "_site").
# Halaman publik tidak memuat isi strategi. Dashboard riset internal TIDAK ikut dipublikasikan.
set -euo pipefail
cd "$(dirname "$0")/.."
rm -rf _site && mkdir -p _site
cp web/*.html web/*.css web/*.js _site/
cp -r web/app web/data web/font _site/
cp web/ikon.svg web/ikon-48.png web/pratinjau.png _site/
[ -f web/_headers ] && cp web/_headers _site/
# data ringkas untuk Beranda, pencarian, dan aplikasi; nama berkas dengan sidik isi supaya boleh disimpan browser
node alat/bahan_model.js _site
node alat/bangun_web.js _site
echo "Web dibangun: $(ls _site | tr '\n' ' ')"
