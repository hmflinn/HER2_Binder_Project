#!/usr/bin/env bash
set -euo pipefail

mkdir -p data/raw/SAbDab

curl -fL --retry 3 \
"https://sabdab.opig.stats.ox.ac.uk/api/download/all-summary" \
-o data/raw/SAbDab/sabdab2_summary_all.csv
