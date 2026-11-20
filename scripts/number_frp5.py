from Bio import SeqIO
from abnumber import Chain
import csv

input_file = "data/raw/lab_binder/lab_HER2_FRP5.fasta"
output_file = "results/tables/FRP5_IMGT_CDRs.csv"

sequence = str(SeqIO.read(input_file, "fasta").seq)

linker = "GGGGSGGGGSGGGGS"
split = sequence.find(linker)

if split == -1 or sequence.count(linker) != 1:
    raise ValueError("Expected one FRP5 linker was not found.")

domains = {
    "VH": sequence[:split],
    "VL": sequence[split + len(linker):]
}

rows = []

for name, seq in domains.items():
    chain = Chain(seq, scheme="imgt", cdr_definition="imgt")

    rows.append({
        "Domain": name,
        "Chain_type": chain.chain_type,
        "Raw_length": len(seq),
        "Numbered_length": len(chain.seq),
        "Unnumbered_tail": chain.tail,
        "CDR1": chain.cdr1_seq,
        "CDR2": chain.cdr2_seq,
        "CDR3": chain.cdr3_seq
    })

with open(output_file, "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(rows)

print("Saved FRP5 IMGT results to:", output_file)

for row in rows:
    print(row)
