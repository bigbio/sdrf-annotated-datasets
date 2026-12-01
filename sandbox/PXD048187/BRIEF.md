# PXD048187 SDRF annotation report

## Study
Crosstalk between type 2 diabetic microenvironment and human adipose tissue-derived pericytes (TripleTOF 5600, label-free DDA). Ahmed TA et al., Stem Cell Res Ther 2024;15:36, DOI 10.1186/s13287-024-03643-1, PMID 38331889, PMC10854071. The paper names PXD048187 in its data availability statement and Europe PMC lists a PRIDE cross-reference, so the linked paper is the right one.

## Scope, evidence and decisions
Status: sandbox. 18 rows x 39 columns, templates ms-proteomics + human (declared on every row). Validated with parse_sdrf for each template (structural pass only; OLS dependencies absent) and with sdrf_review.py ([OK]).

Deposited vs annotated: the PRIDE FTP folder (2024/05/PXD048187, listed live) holds 18 .wiff, 18 .wiff.scan, 18 .mgf and 18 *_searchgui_out.zip. Runs are 180923_{NS,DS}{1-3}_{6,14,30}. All 18 .wiff runs are annotated, one row each (label-free). .wiff.scan companions, .mgf peak lists and SearchGUI zips are not listed as data files. The PX record lists the same 18 raw runs.

Design: human adipose-derived pericytes cultured in DMEM-mega-cell with 10% pooled normal serum (NS, 15 healthy volunteers) or 10% pooled T2DM serum (DS, 15 patients), harvested at 6, 14 and 30 days. File name prefix gives the group (NS/DS), the middle digit the replicate, the suffix the day (STATED mapping from the paper: groups and days; the NS/DS = normal/diabetic reading of the file codes is INFERRED from the paper's NS-PCs / DS-PCs terminology).

Evidence used: organism part adipose tissue (UBERON:0001013) and cell type pericyte (CL:0000669), both verified live in OLS (CL definition checked). Material type = cell (primary cells, not a cell line, so cell-lines template not declared). Trypsin 30:1, DTT reduction, 10 mM IAA alkylation, 120 min gradient, DDA, MS 400-1250 and MS/MS 170-1500 m/z (paper Methods). Search (SearchGUI/X!Tandem/PeptideShaker): precursor 20 ppm, fragment 10 ppm; carbamidomethyl C fixed; oxidation M, acetyl protein N-term, acetyl K, pyro-carbamidomethyl (UNIMOD:26) variable. These come from paper prose; the deposited searchgui_out.zip parameters could not be opened here.

Values left not available: disease, age, sex, developmental stage (donor of the pericytes not described; Methods only cite a prior isolation protocol), dissociation method (not stated; TripleTOF would be CID but that is not in the sources). Culture medium, passage and similar columns are not licensed by the human template and were not added; medium is recorded in the treatment value only as the serum.

## Stated vs inferred, conflicts
- INFERRED: replicates 1-3 recorded as biological replicates; the paper says both "experiments in triplicate" and "each sample was run into triplicates", so they could be technical replicates. Technical replicate = 1 on all rows.
- INFERRED: sampling time = culture duration (6/14/30 days) used for both characteristics[sampling time] and a factor value.
- CONFLICT: Methods give resolutions of 35,000/15,000 (Orbitrap-style wording) but the files are SCIEX .wiff and the PX record says TripleTOF 5600. TripleTOF 5600 (MS:1000932) was used; raw headers were not read.
- Modifications from paper prose, not from deposited search output.

## Review status
pending
