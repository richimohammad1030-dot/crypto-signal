#!/usr/bin/env bash
# Bangun web proyek ke folder _site (dipakai Cloudflare Pages: build command "bash web/build.sh", output "_site").
# Halaman riset publik hanya ringkasan progres (tanpa strategi). Dashboard riset internal TIDAK ikut dipublikasikan.
set -euo pipefail
cd "$(dirname "$0")/.."
rm -rf _site && mkdir -p _site
cp web/*.html web/*.css web/*.js _site/
cp -r web/app _site/app
cp -r web/data _site/data
[ -f web/_headers ] && cp web/_headers _site/
echo "Web dibangun: $(ls _site | tr '\n' ' ')"
