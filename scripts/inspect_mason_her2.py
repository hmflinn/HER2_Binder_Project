import pandas as pd
from pathlib import Path

raw = Path("data/raw/Mason_HER2")

frames = []
for split in ["train", "eval", "test"]:
    data = pd.read_parquet(raw / f"{split}.parquet")
    data["split"] = split
    frames.append(data)

df = pd.concat(frames, ignore_index=True)

print("Total records:", len(df))
print("\nRecords by split and label:")
print(pd.crosstab(df["split"], df["label"]))

print("\nMissing values:")
print(df.isna().sum())

print("\nUnique VH:", df["vh"].nunique())
print("Unique VL:", df["vl"].nunique())
print("Unique pairs:", len(df.drop_duplicates(["vh", "vl"])))

conflicts = df.groupby(["vh", "vl"])["label"].nunique()

print("\nPairs with conflicting labels:")
print((conflicts > 1).sum())

positive = df[df["label"].eq(1)].copy()

print("\nPositive records:", len(positive))
print("Unique positive VH:", positive["vh"].nunique())
print("Unique positive VL:", positive["vl"].nunique())

print("\nPositive VH length distribution:")
print(positive["vh"].str.len().value_counts().sort_index())

print("\nPositive VL length distribution:")
print(positive["vl"].str.len().value_counts().sort_index())

print("\nMost frequent positive VL sequences:")
print(positive["vl"].value_counts().head())

out = Path("results/tables")
out.mkdir(parents=True, exist_ok=True)

summary = {
    "total_records": len(df),
    "positive_records": len(positive),
    "negative_records": df["label"].eq(0).sum(),
    "unique_VH": df["vh"].nunique(),
    "unique_VL": df["vl"].nunique(),
    "unique_pairs": len(df.drop_duplicates(["vh", "vl"])),
    "conflicting_pairs": (conflicts > 1).sum(),
    "missing_values": df.isna().sum().sum(),
    "positive_unique_VH": positive["vh"].nunique(),
    "positive_unique_VL": positive["vl"].nunique(),
    "dominant_positive_VL": positive["vl"].value_counts().iloc[0]
}

pd.Series(summary, name="value").rename_axis(
    "metric"
).to_csv(out / "Mason_dataset_summary.csv")
