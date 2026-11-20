import pandas as pd
from pathlib import Path

raw = Path("data/raw/Mason_HER2")
out = Path("data/processed/candidates")

frames = []
for split in ["train", "eval", "test"]:
    data = pd.read_parquet(raw / f"{split}.parquet")
    data["split"] = split
    frames.append(data)

df = pd.concat(frames, ignore_index=True)

assert df.groupby(["vh", "vl"])["label"].nunique().max() == 1

positive = df[df["label"].eq(1)].copy()
aa = r"[ACDEFGHIKLMNPQRSTVWY]+"

qc = (
    positive["vh"].str.fullmatch(aa, na=False) &
    positive["vl"].str.fullmatch(aa, na=False) &
    positive["vh"].str.len().eq(120) &
    positive["vl"].str.len().eq(107)
)

eligible = positive.loc[qc].copy()
eligible = eligible.drop_duplicates(["vh", "vl"])

print("Total records:", len(df))
print("Positive records:", len(positive))
print("Positive records passing QC:", qc.sum())
print("Unique positive pairs:", len(eligible))

eligible = eligible.rename(columns={"vh": "VH", "vl": "VL"})

sab = pd.read_csv(out / "SAbDab_HER2_curated.csv")
sab_pairs = set(zip(sab["VH"], sab["VL"]))

overlap = [
    (h, l) in sab_pairs
    for h, l in zip(eligible["VH"], eligible["VL"])
]

print("Cross-dataset duplicate pairs:", sum(overlap))
eligible = eligible.loc[[not x for x in overlap]].copy()

eligible = eligible.sort_values(["VH", "VL"])
selected = eligible.sample(n=31, random_state=42)
selected = selected.reset_index(drop=True)

selected["candidate_id"] = [
    f"MAS_{i:03d}" for i in range(1, len(selected) + 1)
]

selected["source"] = "Mason_Alchemab"
selected["format"] = "Paired"
selected["evidence"] = "Positive_binding_label"

selected.to_csv(
    out / "Mason_HER2_curated.csv", index=False
)

print("\nSelected candidates:", len(selected))
print("Unique selected VH:", selected["VH"].nunique())
print("Unique selected VL:", selected["VL"].nunique())
print("\nOriginal partition representation:")
print(selected["split"].value_counts())

for domain in ["VH", "VL"]:
    filename = out / f"Mason_paired_{domain}.fasta"
    with open(filename, "w") as f:
        for _, row in selected.iterrows():
            f.write(f">{row['candidate_id']}_{domain}\n")
            f.write(f"{row[domain]}\n")

print("\nMason candidate metadata and FASTA files exported.")
