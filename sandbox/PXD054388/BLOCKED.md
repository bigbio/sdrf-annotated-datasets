# PXD054388 - BLOCKED (no organism part for an unnamed hiPSC line)

## Established
- Publication: Nature Communications 2024, DOI 10.1038/s41467-024-51821-9, PMID 39191776, PMC11350214.
- Sample-to-file map: the deposited setup_pMS_ADJS.xlsx lists all 48 raw files with condition and type.
  Runs 01-24 are phospho-enriched, runs 25-48 full proteome. Six 3 h conditions (untreated, DKK1
  conditioned medium 1:3, TGFB1 5 ng/mL, FGF2 40 ng/mL, Noggin 200 ng/mL, CHIR99021 3 uM).
  TGFB1 and CHIR99021 runs were deposited but not used in the paper.
- Four independent experiments (paper Methods). Replicate numbers follow the order of the six-condition
  blocks; MaxQuant summary.txt gives runs n and n+24 the same experiment name.
- Search: MaxQuant 1.6.14.0, Trypsin/P (digest Lys-C and trypsin), carbamidomethyl (C) fixed;
  oxidation (M) and protein N-terminal acetylation variable; phospho (STY) variable for runs 01-24 only;
  FTMS MS/MS tolerance 20 ppm. Orbitrap Exploris 480, DDA, label free.
- Draft SDRFs PXD054388-phospho.draft.sdrf.tsv and PXD054388-proteome.draft.sdrf.tsv (24 rows each) are
  built from samples-*.tsv and technical-*.tsv. parse_sdrf (ms-proteomics and human templates, cached
  ontologies) reports warnings only. sdrf-tools rules reports one blocker: organism part is not available.
  They are not finished or reviewed annotations.

## Open question
Neither the paper, its reporting summary nor the PRIDE record names the hiPSC line or its donor tissue;
the cells are described as a gift from Kyung-Min Noh (EMBL). The PRIDE organism part "hiPSC cell" is a
cell term, not an anatomical part. The same study's single-cell EdU series (GEO GSE271478) records
"tissue: embryonic" for its hiPSCs; this is not taken as the donor tissue of an induced line. The
corpus rule rejects both "not available" and "not applicable" here. The cell-lines template was not
applied because it needs a line name.

Reason: the organism part required by the corpus curation rules cannot be established for the unnamed hiPSC line.
Unblock: the submitter names the hiPSC line or its donor tissue, or a curator decides what organism part an
iPSC line of unknown origin takes. Then set characteristics[organism part] in the samples tables, rebuild
(adding the cell-lines template if the line is named) and send for review.

## Public sources
- https://www.ebi.ac.uk/pride/archive/projects/PXD054388
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2024/07/PXD054388/setup_pMS_ADJS.xlsx
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2024/07/PXD054388/txt.zip (parameters.txt, summary.txt)
- https://europepmc.org/article/PMC/PMC11350214
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE271478
