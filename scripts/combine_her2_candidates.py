import pandas as pd
from pathlib import Path

out = Path("data/processed/candidates")

sab = pd.read_csv(out / "SAbDab_HER2_curated.csv")
mas = pd.read_csv(out / "Mason_HER2_curated.csv")

print("SAbDab2 records:", len(sab))
print("Mason records:", len(mas))

columns = [
    "candidate_id", "source", "format",
    "evidence", "VH", "VL",
    "PDB_sources", "SABDAB_ID",
    "compound", "split", "label"
]

sab = sab.reindex(columns=columns)
mas = mas.reindex(columns=columns)
combined = pd.concat([sab, mas], ignore_index=True)

assert len(combined) == 50
assert combined["candidate_id"].is_unique
assert combined["VH"].notna().all()
assert not combined.duplicated(["VH", "VL"]).any()

paired = combined["format"].eq("Paired")
single = combined["format"].eq("Single-domain")

assert combined.loc[paired, "VL"].notna().all()
assert combined.loc[single, "VL"].isna().all()

combined.to_csv(
    out / "HER2_public_candidates.csv", index=False
)

print("\nTotal public candidates:", len(combined))
print("\nCandidates by source:")
print(combined["source"].value_counts())
print("\nCandidates by format:")
print(combined["format"].value_counts())
print("\nAll combined dataset QC checks passed.")
