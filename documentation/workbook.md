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

## Entry 2: Structural Reference Acquisition

Date: 2026-11-20

### Objective
Acquire experimentally characterized HER2-antibody
complexes for comparative sequence and structural analysis.

### Data Source
RCSB Protein Data Bank (https://www.rcsb.org/)

### Structures
- 1N8Z: HER2-trastuzumab complex
- 6OGE: HER2-trastuzumab-pertuzumab complex

### Downloaded Data
FASTA sequences, PDB coordinates, and mmCIF files.

### Chain Assignments
1N8Z:
- A: Trastuzumab light chain
- B: Trastuzumab heavy chain
- C: HER2 antigen

6OGE:
- A: HER2 antigen
- B: Pertuzumab light chain
- C: Pertuzumab heavy chain
- D: Trastuzumab light chain
- E: Trastuzumab heavy chain

### Script
scripts/download_rcsb_references.sh

### Observations
All six files downloaded successfully.
Trastuzumab is represented in both structures,
demonstrating the need for sequence deduplication.

### Storage
Structural reference files: 3.6 MB.
Total project directory: 4.0 MB.

### Next Steps
Bulk acquisition ofBulk acquisition ofBulk acquia
and sequence records.

## SAbDab2 HER2 Antibody Acquisition and Curation

Date: November 20, 2026

### Data acquisition
- Downloaded 22,866 SAbDab2 antibody records.
- Screened antigen names and compound descriptions.
- Identified 55 HER2-associated records.

### Quality control and evidence filtering
- All 55 records passed basic sequence QC.
- Human HER2 complexes: 29 records.
- Supplementary review: 20 records.
- HER2 peptide complexes: 4 records.
- Mutant HER2 complexes: 2 records.
- Selected human HER2 complexes for primary analysis.

### Deduplication and results
- Deduplicated exact VH and VL sequence combinations.
- Removed 10 redundant records.
- Retained 19 unique primary antibody candidates.
- Final dataset: 14 paired and 5 single-domain antibodies.
- Exported curated CSV metadata and separate FASTA files.

### Limitations
- Sequence uniqueness does not establish epitope uniqueness.
- Structural evidence does not establish comparative affinity.
- Metadata-based classification requires careful interpretation.
- Supplementary records were retained for traceability.

