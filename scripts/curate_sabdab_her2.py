import pandas as pd
from pathlib import Path

out = Path("data/processed/candidates")
df = pd.read_csv(out / "SAbDab_HER2_preliminary.csv")

df["source"] = "SAbDab2"
df["PDB_short"] = df["PDB"].str[-4:].str.upper()

df["format"] = df["type"].map({
    "FAB": "Paired",
    "FV": "Paired",
    "SD-H": "Single-domain"
})

human = df["antigen_species"].str.lower().eq("homo sapiens")
direct = df["antigen_name_match"] & human

df["evidence"] = "Supplementary_review"
df.loc[direct, "evidence"] = "Human_HER2_complex"
df.loc[df["PDB_short"].eq("9MTX") & human,
       "evidence"] = "Human_HER2_complex"

df.loc[df["PDB_short"].isin(["8JYQ", "9IUT"]),
       "evidence"] = "HER2_peptide_complex"

df.loc[df["PDB_short"].isin(["8VQD", "9L1S"]),
       "evidence"] = "Mutant_HER2_complex"

aa = r"[ACDEFGHIKLMNPQRSTVWY]+"

heavy_cols = ["VH", "CDR-H1", "CDR-H2", "CDR-H3"]
light_cols = ["VL", "CDR-L1", "CDR-L2", "CDR-L3"]

heavy_ok = df[heavy_cols].apply(
    lambda s: s.str.fullmatch(aa, na=False)
).all(axis=1)

light_ok = df[light_cols].apply(
    lambda s: s.str.fullmatch(aa, na=False)
).all(axis=1)

paired_ok = df["format"].eq("Paired") & light_ok
single_ok = df["format"].eq("Single-domain") & df["VL"].isna()

df["sequence_QC"] = heavy_ok & (paired_ok | single_ok)

primary = df.loc[
    df["sequence_QC"] &
    df["evidence"].eq("Human_HER2_complex")
].copy()

print("Records screened:", len(df))
print("Records passing sequence QC:", df["sequence_QC"].sum())
print("\nEvidence categories:")
print(df["evidence"].value_counts())
print("\nPrimary records before deduplication:", len(primary))

keys = ["VH", "VL"]

primary["PDB_sources"] = primary.groupby(
    keys, dropna=False
)["PDB_short"].transform(
    lambda s: ";".join(sorted(set(s)))
)

primary["record_count"] = primary.groupby(
    keys, dropna=False
)["PDB"].transform("size")

primary = primary.sort_values(["PDB_short", "SABDAB_ID"])
unique = primary.drop_duplicates(subset=keys).copy()

unique = unique.reset_index(drop=True)
unique["candidate_id"] = [
    f"SAB_{i:03d}" for i in range(1, len(unique) + 1)
]

df.to_csv(out / "SAbDab_HER2_QC_all.csv", index=False)
unique.to_csv(out / "SAbDab_HER2_curated.csv", index=False)

print("\nUnique primary antibodies:", len(unique))
print("Duplicate records removed:", len(primary) - len(unique))
print("\nUnique antibody formats:")
print(unique["format"].value_counts())

def write_fasta(data, column, filename):
    with open(out / filename, "w") as f:
        for _, row in data.iterrows():
            if pd.notna(row[column]):
                f.write(
                    f">{row['candidate_id']}_{column}\n"
                    f"{row[column]}\n"
                )

paired = unique[unique["format"].eq("Paired")]
single = unique[unique["format"].eq("Single-domain")]

write_fasta(paired, "VH", "SAbDab_paired_VH.fasta")
write_fasta(paired, "VL", "SAbDab_paired_VL.fasta")
write_fasta(single, "VH", "SAbDab_single_domain.fasta")

print("\nCurated metadata and FASTA files exported.")
