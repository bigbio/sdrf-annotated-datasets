# PXD033358 SDRF annotation report

## Study
Epigenetic-focused CRISPR/Cas9 screen identifies ASH2L as a regulator of glioblastoma cell survival (Ozyerli-Goknar et al., Cell Commun Signal 2023; PMID 37974198, PMCID PMC10652464, DOI 10.1186/s12964-023-01335-6). The paper's Data Availability statement cites PXD033358. The MS part is GFP-affinity purification-MS (label-free, MaxQuant LFQ) of ASH2L-GFP in U87MG and U373 glioblastoma cells.

## Scope, evidence and decisions
Status: sandbox. 24 rows = 24 deposited raw files (EO277-EO300, listed from the PRIDE FTP folder 2024/01/PXD033358; 24 .index files and 2 mqpar.xml, 2 proteinGroups.ser, MS_experiment_summary.xlsx are not raw runs). Deposited = annotated = 24; no blanks were deposited.

Run-to-sample map STATED: deposited MaxQuant U87MG-mqpar.xml (EO277-EO288) and u373-mqpar.xml (EO289-EO300) list raw files and experiment names as parallel arrays: C-A1,A2,A3, C-GFP1,2,3, N-A1,A2,A3, N-GFP1,2,3 (per cell line). Decoded: C = cytoplasmic extract, N = nuclear extract (paper and PRIDE protocol: nuclear and cytoplasmic extracts, Dignam), A = ASH2L-GFP bait (INFERRED from the code, see below), GFP = control, replicates 1-3 ("in triplicates").
Instrument Orbitrap Fusion Lumos (PX record, PRIDE protocol text; raw headers not read). Trypsin on-bead digestion, DDA, label-free. Search settings from mqpar.xml (MaxQuant 1.6.17.0): fixed Carbamidomethyl (C), variable Oxidation (M) and Acetyl (Protein N-term), Trypsin/P, 2 missed cleavages, main search 4.5 ppm, human UniProt reviewed (June 2017) + GFP fasta. PRIDE says "No PTMs"; the deposited search wins.
Cell lines: Cellosaurus U-87MG ATCC (CVCL_0022, glioblastoma, male) and U-373MG ATCC (CVCL_2219, male). Disease glioblastoma (MONDO:0018177, verified in OLS) as the paper calls both glioblastoma lines.

## Values left not available / not applicable and why
- cell type, age: not stated per sample (Cellosaurus gives no age for U-87MG; paper silent). Sex male taken from Cellosaurus, not the paper.
- culture medium: not in the paper's main text (may be in Supplementary); left not available, a reviewer should check the supplement.
- dissociation method, fragment mass tolerance: not stated in mqpar.xml or the text.
- Carbamidomethyl is from the search; reduction/alkylation reagents are unstated (DTT is in the elution buffer; columns omitted).
- Factor values: cellular compartment and bait (no licensed characteristics column used for compartment).

## Inferred vs stated
INFERRED: (1) "A" = ASH2L-GFP bait and "GFP" = GFP-only control; the deposited MS_experiment_summary.xlsx (binary, not readable here) probably states this. PRIDE protocol mentions GBP beads vs control beads, so "GFP" could mean control-bead/non-GFP pull-down or GFP-only cells. (2) Replicates 1-3 treated as biological replicates. (3) U373 provenance (ATCC vs Uppsala) unstated; ATCC entry used, but Cellosaurus flags it as a U-251MG derivative (misidentified) and U-87MG ATCC as of unknown origin; Uppsala alternatives are CVCL_2818 and CVCL_GP63. (4) organism part brain from the PRIDE record only.

## Conflicts
PRIDE modifications "No PTMs" vs mqpar variable Oxidation/Acetyl (mqpar used). Paper says MaxQuant 1.5.3.30 while mqpar says 1.6.17.0 (mqpar used, not recorded in SDRF). PRIDE protocol says match between runs selected; mqpar says False.

SDRF file(s): PXD033358.sdrf.tsv, 24 rows x 35 columns, templates ms-proteomics + human + cell-lines (v1.1.0); validated per template with parse_sdrf (--use_ols_cache_only, structural only, OLS deps not installed) and sdrf_review.py [OK]. Ontology accessions checked by hand: MONDO:0018177, CVCL_0022, CVCL_2219 (live), others from the PX record/examples.

## Review status
pending
