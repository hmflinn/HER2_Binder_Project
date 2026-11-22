import pandas as pd
from pathlib import Path

df = pd.read_csv(
    "data/processed/candidates/HER2_public_candidates.csv"
)

out = Path("data/processed/alignments")
out.mkdir(parents=True, exist_ok=True)

for domain in ("VH", "VL"):
    path = out / f"HER2_{domain}_unaligned.fasta"
    count = 0

    with open(path, "w") as handle:
        for _, row in df.iterrows():
            seq = row[domain]
            if pd.isna(seq):
                continue
            handle.write(
                f">{row['candidate_id']}\n{seq}\n"
            )
            count += 1

    print(f"{domain}: {count} sequences")
    print(f"Saved: {path}")
