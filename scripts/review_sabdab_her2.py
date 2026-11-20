import pandas as pd

df = pd.read_csv("data/processed/candidates/SAbDab_HER2_preliminary.csv")

cols = ["PDB", "SABDAB_ID", "Hchain", "Lchain",
        "antigen_name", "antigen_species", "type", "compound"]

review = df[cols].sort_values(["SABDAB_ID", "PDB"])

review.to_csv("data/processed/candidates/SAbDab_HER2_review.csv", index=False)

print(review.to_string(index=False))
