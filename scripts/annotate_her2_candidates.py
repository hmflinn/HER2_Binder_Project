import pandas as pd
from abnumber import Chain
from pathlib import Path

INPUT = Path("data/processed/candidates/HER2_public_candidates.csv")
OUTPUT = Path("results/tables/HER2_IMGT_CDR_annotations.csv")
FAILURES = Path("results/tables/HER2_IMGT_failures.csv")

df = pd.read_csv(INPUT)
records = []
failures = []

for _, row in df.iterrows():
    for domain in ("VH", "VL"):
        seq = row[domain]
        if pd.isna(seq) or not str(seq).strip():
            continue
        try:
            chain = Chain(str(seq), scheme="imgt",
                          cdr_definition="imgt")
            if chain.chain_type not in ("H", "K", "L"):
                raise ValueError("Unexpected chain type")
            cdr1 = chain.cdr1_seq
            cdr2 = chain.cdr2_seq
            cdr3 = chain.cdr3_seq
            records.append({
                "candidate_id": row["candidate_id"],
                "source": row["source"],
                "domain": domain,
                "chain_type": chain.chain_type,
                "sequence_length": len(str(seq)),
                "CDR1": cdr1, "CDR1_length": len(cdr1),
                "CDR2": cdr2, "CDR2_length": len(cdr2),
                "CDR3": cdr3, "CDR3_length": len(cdr3)
            })
        except Exception as exc:
            failures.append({
                "candidate_id": row["candidate_id"],
                "domain": domain,
                "error": str(exc)
            })

OUTPUT.parent.mkdir(parents=True, exist_ok=True)
pd.DataFrame(records).to_csv(OUTPUT, index=False)
pd.DataFrame(
    failures, columns=["candidate_id", "domain", "error"]
).to_csv(FAILURES, index=False)

result = pd.DataFrame(records)
print("Expected variable domains: 95")
print("Successfully annotated:", len(result))
print("Numbering failures:", len(failures))
if not result.empty:
    print("\nAnnotated domains:")
    print(result.groupby(["source", "domain"]).size())
    print("\nCDR3 length summary:")
    print(result.groupby("domain")["CDR3_length"].describe())
