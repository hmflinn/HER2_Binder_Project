# HER2 Binder Project Workbook

## Entry 1: Reference Sequence Preparation

### Objective
Establish the human HER2 reference sequence and
characterize the existing FRP5 reference binder.

### Data
- UniProt accession: P04626
- Full-length HER2: 1255 amino acids
- HER2 extracellular domain: 630 amino acids
- FRP5 scFv: 243 amino acids

### Analysis
The extracellular domain was extracted using
Biopython with residues 23-652 from UniProt.

FRP5 was separated into VH and VL domains using
its flexible linker sequence. Variable domains were
processed using AbNumber with IMGT numbering
and IMGT CDR definitions.

### Scripts
- scripts/extract_her2_ecd.py
- scripts/number_frp5.py

### Outputs
- human_HER2_ECD.fasta
- FRP5_IMGT_CDRs.csv

### Limitations
Sequence similarity does not establish epitope
similarity or experimental binding affinity.
Different antibody architectures must be considered
during comparative sequence analysis.

### Next Steps
Acquire and inspect publicly available HER2-binding
antibody sequence and structural datasets.
