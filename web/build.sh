#!/usr/bin/env bash
# Bangun web proyek ke folder _site (dipakai Cloudflare Pages: build command "bash web/build.sh", output "_site").
# Halaman publik tidak memuat isi strategi. Dashboard riset internal TIDAK ikut dipublikasikan.
set -euo pipefail
cd "$(dirname "$0")/.."
rm -rf _site && mkdir -p _site
cp web/*.html web/*.css web/*.js _site/
cp -r web/app web/data web/font web/unduh _site/
cp web/ikon.svg web/ikon-48.png web/pratinjau.png _site/
# pratinjau saja: izinkan aplikasi Android versi uji tampil satu layar penuh
if [ "${CF_PAGES_BRANCH:-main}" != main ]; then mkdir -p _site/.well-known; echo '[{"relation":["delegate_permission/common.handle_all_urls"],"target":{"namespace":"android_app","package_name":"dev.mytradepro.app.uji","sha256_cert_fingerprints":["DA:04:E7:00:A8:79:4C:26:22:54:F1:B3:6A:31:2D:B4:35:4B:BF:91:D9:20:0F:BC:08:D4:36:1A:50:FB:F4:BC"]}}]' > _site/.well-known/assetlinks.json; fi
[ -f web/_headers ] && cp web/_headers _site/
# data ringkas untuk Beranda, pencarian, dan aplikasi; nama berkas dengan sidik isi supaya boleh disimpan browser
node alat/bangun_web.js _site
echo "Web dibangun: $(ls _site | tr '\n' ' ')"
