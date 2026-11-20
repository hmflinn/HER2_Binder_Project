#!/usr/bin/env bash
set -euo pipefail

for id in 1N8Z 6OGE; do
    mkdir -p "data/raw/SAbDab/$id"

    curl -fL "https://files.rcsb.org/download/${id}.pdb" \
        -o "data/raw/SAbDab/$id/${id}.pdb"

    curl -fL "https://files.rcsb.org/download/${id}.cif" \
        -o "data/raw/SAbDab/$id/${id}.cif"

    curl -fL "https://www.rcsb.org/fasta/entry/${id}/display" \
        -o "data/raw/SAbDab/$id/${id}.fasta"
done
