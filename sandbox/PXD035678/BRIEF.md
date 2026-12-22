# PXD035678 SDRF annotation report

## Study
Proteomics and metabolomics analyses of Streptococcus agalactiae isolates from human and animal sources (CCHE-57357, Cairo, Egypt; batch iran-egypt-1). Sci Rep 2023, DOI 10.1038/s41598-023-47976-y (Data Availability cites PXD035678; paper verified to cite the accession). PX record: TripleTOF 5600+, Bos taurus + Homo sapiens (host species; the sample organism is the bacterium).

Status: **sandbox** (SDRF written and validates; run-to-origin mapping is partly INFERRED, see below).

## Scope, evidence and decisions
Annotated 24 rows (24 .wiff runs x 1 label-free channel), 28 columns, template ms-proteomics v1.1.0 only (bacterial samples; no organism/cell-line template applies).

Deposited-vs-annotated reconciliation (file list derived from the PROXI record, `datasetFiles`, 72 entries): 24 `.wiff` + 24 `.wiff.scan` + 24 `.group` (ProteinPilot output). `comment[data file]` lists only the 24 `.wiff` (vendor raw); `.wiff.scan` is the companion file and `.group` a search output. Stems (all prefixed `220208-`): 6, 7, 8s, 10s, 11, 17s, 18s, 19, 20, 21, 22, 24, 25S, 27S, 29S, 33S, 34, 40, 46, 75, 91, 105, 172, R. Every run has a sample, none excluded.

Evidence for run to sample (STATED vs INFERRED):
- STATED: the paper analysed 23 proteomes (16 human-origin isolates from vagina of women, 7 animal isolates from cow mastitis milk) plus reference strain ATCC 12386.
- STATED (Discussion, isolate codes): code 7 and 24 human; 20, 40, 46, 75, 91, 105, 172 animal (bovine).
- INFERRED: that the numeric file stem equals the isolate code (consistent: all 9 codes mentioned exist as stems, and the 7 named animal codes equal exactly the stated animal count of 7).
- INFERRED: the remaining 14 numeric stems (6, 8s, 10s, 11, 17s, 18s, 19, 21, 22, 25S, 27S, 29S, 33S, 34) are human, by elimination (16 human = 14 + codes 7 and 24). No source maps them directly.
- INFERRED: stem `R` = reference strain ATCC 12386 (23 numeric stems + one non-numeric stem; not stated). Its origin is therefore `not available`.
- The meaning of the `s`/`S` suffix on 8 stems is unknown; it is kept in the assay name and data file name as deposited and not interpreted.
- The deposited `.group` files (ProteinPilot) and Supplementary Tables 3/4 (MOESM13/14, per-group proteome details) could not be read (FTP listing timed out, one attempt; Springer ESM blocked by robots), so no direct key exists.

Sample characteristics: organism Streptococcus agalactiae (NCBITaxon:1311, verified OLS). `organism part` = isolation site: vagina (UBERON:0000996) for human isolates, milk (UBERON:0001913) for animal isolates (both verified in OLS); used as `factor value[organism part]` (host origin contrast). `disease` = mastitis (MONDO:0006849, verified) for the animal isolates (stated as "cow mastitis"); `not available` for human isolates (no diagnosis stated) and the reference. `cell type` = not applicable (bacterium). `material type` = cell. Each isolate is one source with biological replicate 1, technical replicate 1 (no replicate runs deposited or described).

Technical: label free; DDA (Methods: 40 most intense ions, DDA, charge 2-5); TripleTOF 5600+ (MS:1002584 verified; PROXI and paper agree; raw header not read); trypsin 40:1; 8 M urea lysis, TCEP 5 mM reduction (PRIDE:0000609 verified), iodoacetamide 10 mM alkylation; 120 min gradient; ProteinPilot against S. agalactiae UniProt (24,299 entries), 1% protein FDR.

## Values left not available / not applicable
- dissociation method, collision energy: not stated in the Methods (CID is typical for TripleTOF but not stated; not asserted).
- precursor/fragment mass tolerance: not stated (ProteinPilot, no tolerances in Methods).
- fractionation method: Methods describe no fractionation (stage-tip cleanup only); kept `not available` rather than asserting none; fraction identifier 1.
- origin/disease of the `R` run and disease of the human runs: see above.
- cell type: not applicable (prokaryote).

## Conflicts / inferred modifications
- PX record says "No PTMs"; the paper states cysteine alkylation with iodoacetamide. `Carbamidomethyl (C) Fixed` is therefore INFERRED from the stated wet-lab alkylation; the deposited ProteinPilot `.group` search settings were not read. No variable modifications asserted (Methods mention "biological modifications as ID focus" in ProteinPilot, unspecified).
- PRIDE API not attempted (not needed); PRIDE FTP directory listing attempted once and timed out.
- Metabolomics (LC-MS) data are not part of this PXD.

## Validation
`parse_sdrf validate-sdrf --template ms-proteomics --use_ols_cache_only`: pass (OLS dependencies not installed locally, so structural only; all ontology accessions were checked live in OLS). BigBio `sdrf_review.py`: [OK].

## Review status
pending
