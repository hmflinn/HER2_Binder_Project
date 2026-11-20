import pandas as pd
from pathlib import Path

df = pd.read_csv("data/raw/SAbDab/sabdab2_summary_all.csv", low_memory=False)

pattern = r"\bHER[\s_-]*2\b|\bERBB[\s_-]*2\b|CD340|P04626|epidermal growth factor receptor[\s_-]*2"

a = df["antigen_name"].str.contains(pattern, case=False, na=False)
b = df["compound"].str.contains(pattern, case=False, na=False)

hits = df.loc[a | b].copy()
hits["antigen_name_match"] = a.loc[hits.index]
hits["compound_match"] = b.loc[hits.index]

out = Path("data/processed/candidates")
out.mkdir(parents=True, exist_ok=True)
hits.to_csv(out / "SAbDab_HER2_preliminary.csv", index=False)

print("Total database records:", len(df))
print("Antigen matches:", a.sum())
print("Compound matches:", b.sum())
print("Potential HER2 records:", len(hits))

for col in ["PDB", "SABDAB_ID", "VH", "VL"]:
    print("Unique", col, ":", hits[col].nunique())

for col in ["antigen_name", "antigen_species", "agtaxid", "type", "method"]:
    print("\n", col)
    print(hits[col].value_counts(dropna=False))

print("\nMissing VH:", hits["VH"].isna().sum())
print("Missing VL:", hits["VL"].isna().sum())
