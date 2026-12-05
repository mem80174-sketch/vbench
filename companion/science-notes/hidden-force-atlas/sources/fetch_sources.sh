#!/usr/bin/env bash
# Re-download the arXiv PDFs the digitisers read (not redistributed here: the papers are the authors'/publishers' copyright).
# Usage: bash fetch_sources.sh   then   python digitize_*.py (each script says which PDF/page it reads).
set -e
for id in 1004.1313 1712.00483 2002.11761 2209.15487 2512.14110 2410.17036 2111.05543 2306.16213 hep-ph/0611184; do
  f=$(echo "$id" | tr / _).pdf
  [ -f "$f" ] || curl -sL -A "Mozilla/5.0" -o "$f" "https://arxiv.org/pdf/$id"
  [ -f "${f%.pdf}.txt" ] || pdftotext -layout "$f" "${f%.pdf}.txt"
  sleep 3
done
# embedded raster figures used by the raster digitisers (poppler pdfimages names them mic-000.png ... / alps2-000.png ...)
[ -f mic-000.png ] || pdfimages -png 1712.00483.pdf mic
[ -f alps2-000.png ] || pdfimages -png 2512.14110.pdf alps2
