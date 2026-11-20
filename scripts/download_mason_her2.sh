#!/usr/bin/env bash
set -euo pipefail

mkdir -p data/raw/Mason_HER2

BASE="https://huggingface.co/datasets/alchemab/her2-binding-prediction"
REV="da22be55090dee8de930b23867d83d6803fe3c43"
URL="$BASE/resolve/$REV"

curl -fL --retry 3 \
"$URL/data/train-00000-of-00001-4ccfd04d6104913b.parquet" \
-o data/raw/Mason_HER2/train.parquet

curl -fL --retry 3 \
"$URL/data/eval-00000-of-00001-d9dc366ca2a5767a.parquet" \
-o data/raw/Mason_HER2/eval.parquet

curl -fL --retry 3 \
"$URL/data/test-00000-of-00001-9034cf6b2f1fb3b3.parquet" \
-o data/raw/Mason_HER2/test.parquet

curl -fL --retry 3 \
"$URL/README.md" \
-o data/raw/Mason_HER2/README.md
