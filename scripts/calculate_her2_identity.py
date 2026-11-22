from Bio import AlignIO
from pathlib import Path
import pandas as pd
import numpy as np

IN_DIR = Path("data/processed/alignments")
OUT_DIR = Path("results/tables")
OUT_DIR.mkdir(parents=True, exist_ok=True)

metadata = pd.read_csv(
    "data/processed/candidates/HER2_public_candidates.csv"
).set_index("candidate_id")

def pair_identity(a, b):
    pairs = [
        (x, y) for x, y in zip(str(a), str(b))
        if x != "-" and y != "-"
    ]
    if not pairs:
        return np.nan
    matches = sum(x == y for x, y in pairs)
    return 100 * matches / len(pairs)

for domain in ("VH", "VL"):
    aln = AlignIO.read(
        IN_DIR / f"HER2_{domain}_aligned.fasta", "fasta"
    )
    ids = [record.id for record in aln]
    matrix = np.zeros((len(aln), len(aln)))

    for i in range(len(aln)):
        for j in range(len(aln)):
            matrix[i, j] = pair_identity(
                aln[i].seq, aln[j].seq
            )

    identity = pd.DataFrame(
        matrix, index=ids, columns=ids
    )
    identity.to_csv(
        OUT_DIR / f"HER2_{domain}_identity_matrix.csv"
    )

    pairs = []
    for i in range(len(ids)):
        for j in range(i + 1, len(ids)):
            pairs.append({
                "domain": domain,
                "candidate_1": ids[i],
                "candidate_2": ids[j],
                "source_1": metadata.loc[ids[i], "source"],
                "source_2": metadata.loc[ids[j], "source"],
                "identity_percent": matrix[i, j]
            })

    pairs = pd.DataFrame(pairs)
    pairs.to_csv(
        OUT_DIR / f"HER2_{domain}_pairwise_identity.csv",
        index=False
    )

    print(f"\n{domain}: {len(ids)} sequences")
    print("Pairwise comparisons:", len(pairs))
    print("Median identity:",
          round(pairs.identity_percent.median(), 2))
    print("Minimum identity:",
          round(pairs.identity_percent.min(), 2))
    print("Maximum identity:",
          round(pairs.identity_percent.max(), 2))
