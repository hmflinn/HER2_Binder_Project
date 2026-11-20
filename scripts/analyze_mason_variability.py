import pandas as pd
import numpy as np
from pathlib import Path

raw = Path("data/raw/Mason_HER2")
out = Path("results/tables")

frames = [
    pd.read_parquet(raw / f"{s}.parquet")
    for s in ["train", "eval", "test"]
]

df = pd.concat(frames, ignore_index=True)

positive = df[df["label"].eq(1)].copy()

aa = r"[ACDEFGHIKLMNPQRSTVWY]+"

qc = (
    positive["vh"].str.fullmatch(aa, na=False) &
    positive["vl"].str.fullmatch(aa, na=False)
)

positive = positive.loc[qc].copy()
positive = positive.drop_duplicates(["vh", "vl"])

print("Unique positive pairs passing QC:", len(positive))

def position_entropy(sequences, chain):
    lengths = sequences.str.len()
    assert lengths.nunique() == 1

    records = []
    for i in range(int(lengths.iloc[0])):
        freq = sequences.str[i].value_counts(normalize=True)
        entropy = -(freq * np.log2(freq)).sum()
        records.append({
            "chain": chain,
            "position": i + 1,
            "entropy": entropy,
            "unique_aa": len(freq),
            "consensus_aa": freq.index[0],
            "consensus_frequency": freq.iloc[0]
        })
    return pd.DataFrame(records)

vh = position_entropy(positive["vh"], "VH")
vl = position_entropy(positive["vl"], "VL")

results = pd.concat([vh, vl], ignore_index=True)

results.to_csv(
    out / "Mason_position_entropy.csv", index=False
)

print("\nVH variable positions:", (vh["entropy"] > 0).sum())
print("VL variable positions:", (vl["entropy"] > 0).sum())

print("\nTop 15 variable VH positions:")
print(vh.nlargest(15, "entropy").to_string(index=False))

print("\nTop 15 variable VL positions:")
print(vl.nlargest(15, "entropy").to_string(index=False))

print("\nPosition entropy table exported.")
