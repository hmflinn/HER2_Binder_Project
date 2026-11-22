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
Bulk acquisition of HER2 antibody metadata and sequence records.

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


## Mason HER2 Dataset Acquisition

Date: November 20, 2026

- AVIDa-hHER2 access was unsuccessful.
- Selected the public Alchemab HER2 dataset.
- Original source: Mason et al. (2021).
- Downloaded all three Parquet partitions.
- Total records: 22,779.
- Local dataset storage: 416 KB.

### Dataset characteristics
- Contains VH, VL, and binary binding labels.
- Label 1: binder; label 0: non-binder.
- Previously undersampled and deduplicated by Alchemab.
- Installed PyArrow 26.0.1 for Parquet processing.
- Engineered variants will be distinguished from structural antibodies.


### Complete dataset inspection
- Total records: 22,779.
- Positive records: 11,413.
- Negative records: 11,366.
- Unique VH/VL pairs: 22,777.
- Redundant sequence pairs: 2.
- Missing values: 0.
- Conflicting binding labels: 0.

### Positive sequence characteristics
- Unique positive VH sequences: 11,277.
- Unique positive VL sequences: 135.
- All positive VH sequences: 120 amino acids.
- All positive VL sequences: 107 amino acids.
- Dominant VL sequence: 11,279 positive records (98.83%).

### Biological interpretation
- Dataset is dominated by a conserved antibody scaffold.
- Engineered variants are not independent antibody families.
- Sequence diversity will be evaluated separately by source.
- Binding labels do not provide comparative affinity measurements.


## Mason Position-Specific Sequence Variability

- Retained 11,411 unique positive VH/VL pairs.
- Removed two redundant positive sequence pairs.
- Calculated Shannon entropy at each sequence position.
- VH: 10 variable positions (99-108).
- VL: 9 variable positions (89-97).
- Coordinates represent raw amino acid positions.

### Sequence variability results
- Maximum VH entropy: 3.879666 bits at position 101.
- Maximum VL entropy: 0.109651 bits at position 93.
- Sequence diversity is concentrated in localized regions.
- VH exhibits substantially greater amino acid diversity.
- CDR boundaries require standardized antibody numbering.
- Results exported to Mason_position_entropy.csv.


## Mason HER2 Candidate Curation

- Retained positive binding labels.
- All 11,413 positive records passed sequence QC.
- Removed two redundant VH/VL sequence pairs.
- Removed one exact pair shared with SAbDab2.
- Final eligible population: 11,410 unique pairs.
- Randomly sampled 31 pairs using seed 42.

### Sampling results
- Selected 31 unique VH/VL pairs.
- Unique selected VH sequences: 31.
- Unique selected VL sequences: 1.
- Original partitions: train 22, eval 6, test 3.
- Sampling was descriptive rather than affinity-based.
- Full Mason entropy analysis retained all 11,411 pairs.

## Combined Public HER2 Antibody Dataset

- Integrated 19 SAbDab2 and 31 Mason antibody entities.
- Final public collection: 50 antibody entities.
- Paired antibodies: 45.
- Single-domain antibodies: 5.
- All combined dataset QC checks passed.
- FRP5 retained separately as a laboratory reference.
- Source and evidence metadata preserved.

## Computational Environment Validation

- MAFFT version 7.526 installed.
- R version 4.6.1 available.
- All six required R packages installed.
- AbNumber and ANARCI functionality confirmed.
- IMGT numbering tested using SAB_001.
- Heavy and kappa light chains correctly identified.
- All six CDR regions successfully extracted.


## Figure 1: Mason Antibody Sequence Variability

- Generated using R, ggplot2, dplyr and patchwork.
- Input: Mason_position_entropy.csv.
- Analysis includes 11,411 unique positive pairs.
- Panel A: VH position-specific Shannon entropy.
- Panel B: VL position-specific Shannon entropy.
- Panel C: conserved and variable positions.

### Figure 1 results
- VH conservation: 110/120 positions (91.67%).
- VL conservation: 98/107 positions (91.59%).
- Maximum VH entropy: 3.879666 bits.
- Maximum VL entropy: 0.109651 bits.
- Maximum VH entropy was 35.4-fold greater.
- Entropy panels use different vertical scales.
- Coordinates represent raw sequence positions.

### Figure 1 outputs
- Script: scripts/plot_mason_entropy.R
- PNG: results/figures/Mason_sequence_entropy.png
- PDF: results/figures/Mason_sequence_entropy.pdf
- PNG resolution: 300 DPI.
- PDF exported in vector format.
- Figure dimensions: 8 x 10 inches.
- Figure visually reviewed and approved.


## HER2 Sequence Analysis

### IMGT annotation
- Annotated 50 VH and 45 VL sequences using AbNumber.
- All 95 variable domains were successfully annotated.
- VH CDR3 lengths ranged from 7 to 17 amino acids.
- VL CDR3 lengths ranged from 9 to 11 amino acids.
- Output: results/tables/HER2_IMGT_CDR_annotations.csv

### Multiple-sequence alignment
- Aligned VH and VL sequences separately using MAFFT.
- VH alignment: 50 sequences, 124 columns.
- VL alignment: 45 sequences, 115 columns.
- Alignments saved in data/processed/alignments/.

### Pairwise sequence identity
- Calculated pairwise identity from MAFFT alignments.
- Compared 1,225 VH sequence pairs.
- Compared 990 VL sequence pairs.
- Overall median VH identity: 74.79%.
- Overall median VL identity: 100%.
- Within Mason VH median identity: 94.17%.
- Within Mason VL median identity: 100%.
- Within SAbDab2 VH median identity: 57.52%.
- Within SAbDab2 VL median identity: 59.63%.
- Pairwise comparisons are not independent observations.
- Identity does not establish binding affinity or specificity.

### Candidate prioritization
- Selected 10 paired candidates from the 50-candidate dataset.
- Included 9 SAbDab2 and 1 Mason candidate.
- All 10 candidates have both VH and VL sequences.
- Nine candidates have associated PDB references.
- Considered sequence diversity and structural evidence.
- Selection was exploratory, not globally optimized.
- Sequence similarity does not predict binding affinity.
- Shortlist: results/tables/HER2_candidate_shortlist.csv
- Script: scripts/create_her2_shortlist.py

