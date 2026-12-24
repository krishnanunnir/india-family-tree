#!/bin/bash
# Save one user-selected official CEO Kerala SIR-2002 PDF locally and verify %PDF magic bytes.
set -euo pipefail
[[ $# == 2 && "$1" == https://www.ceo.kerala.gov.in/*.pdf && "$2" =~ ^[a-zA-Z0-9_-]+$ ]] || {
  echo 'Usage: fetch_sir2002.sh HTTPS_PDF_URL local_label' >&2
  exit 2
}
mkdir -p .local
tmp=$(mktemp .local/download.XXXXXX)
trap 'rm -f "$tmp"' EXIT
curl -fsS --max-time 120 -o "$tmp" "$1"
[[ "$(head -c 5 "$tmp")" == '%PDF-' ]] || { echo 'Expected %PDF- header (portal may have returned an HTML error page)' >&2; exit 1; }
ln -f "$tmp" ".local/$2.pdf"
echo "Saved .local/$2.pdf"
