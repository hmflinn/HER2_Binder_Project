from Bio import SeqIO
from Bio.SeqRecord import SeqRecord

input_file = "data/raw/HER2_reference/human_HER2.fasta"
output_file = "data/processed/HER2_reference/human_HER2_ECD.fasta"

her2 = SeqIO.read(input_file, "fasta")

# UniProt P04626: extracellular domain, amino acids 23–652
ecd_sequence = her2.seq[22:652]

ecd = SeqRecord(
    ecd_sequence,
    id="Human_HER2_ECD_P04626_aa23-652",
    description="UniProt P04626; extracellular domain"
)

SeqIO.write(ecd, output_file, "fasta")

print("Full-length HER2:", len(her2.seq), "aa")
print("HER2 ECD:", len(ecd.seq), "aa")
print("Saved to:", output_file)
