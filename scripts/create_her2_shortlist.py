from pathlib import Path
import pandas as pd

INPUT = Path("data/processed/candidates/HER2_public_candidates.csv")
OUTPUT = Path("results/tables/HER2_candidate_shortlist.csv")

reasons = {
    "SAB_002": "Structural reference candidate",
    "SAB_009": "Distinct VH background",
    "SAB_001": "Structural comparison reference",
    "MAS_028": "Representative Mason variant",
    "SAB_014": "Low sequence redundancy",
    "SAB_004": "Additional sequence diversity",
    "SAB_007": "Distinct VL background",
    "SAB_012": "Additional paired antibody",
    "SAB_006": "Distinct VL background",
    "SAB_010": "Additional paired antibody"
}

df = pd.read_csv(INPUT)

selected = df[df["candidate_id"].isin(reasons)].copy()

assert len(selected) == 10, "Expected exactly 10 candidates"

selected["VH_length"] = selected["VH"].str.len()
selected["VL_length"] = selected["VL"].str.len()

selected["selection_rationale"] = selected["candidate_id"].map(reasons)

columns = [
    "candidate_id",
    "source",
    "format",
    "VH_length",
    "VL_length",
    "PDB_sources",
    "selection_rationale"
]

selected = selected[columns]
selected = selected.set_index("candidate_id")
selected = selected.loc[list(reasons)].reset_index()

OUTPUT.parent.mkdir(parents=True, exist_ok=True)
selected.to_csv(OUTPUT, index=False)

print(selected.to_string(index=False))
print("\nSaved:", OUTPUT)
