# PXD073302 SDRF annotation report

## Study
Multiple self-healing palmoplantar carcinoma (MSPC) proteomics: healthy skin vs hyperkeratotic inflammatory lesion (HL) vs MSPC keratoacanthoma (KA). Paper: Dobre et al., Int J Mol Sci 2026, 27(9):3775, "Mast Cells Are a Reservoir of NLRP1 in Human Skin", DOI 10.3390/ijms27093775, PMID 42123364, PMC13164440 (cites PXD073302 in Methods 4.4; verified).

## Scope, evidence and decisions
annotated 9 rows (3 samples x 3 technical LC-MS/MS runs), 29 columns; templates ms-proteomics + human.

Deposited (PRIDE FTP listing, re-derived): HL_run1-3, Healthy_skin_run1-3, MSPC_KA_run1-3 as .wiff (+ .wiff.scan companions, not listed as data files) and pg_matrix_exp_MSPC_6aug25_v3.tsv (DIA-NN protein-group matrix, not read: FTP fetch timed out). All 9 .wiff runs annotated; 0 excluded.

Stated (paper Methods 4.4 / Results): "For each sample (biopsy), three technical LC-MS/MS replicate runs"; MS cohort is MSPC-KA n=1, MSPC-HL n=1, healthy skin n=1 biopsy. TripleTOF 5600+, DIA SWATH-MS 64 variable windows, trypsin 1:50 16 h, DTT reduction, iodoacetamide alkylation, peptide MonoSpin C18 cleanup, DIA-NN 1.9 / PeakView / Skyline.
Run to sample mapping is by file-name prefix (HL, Healthy_skin, MSPC_KA) and run1-3 = the three technical replicates (INFERRED from names; consistent with the paper).
KA organism part: all MSPC KAs were plantar, so "skin of sole of pes" (UBERON:0013778) is stated; which of the 3 KAs (2016/2023/2025) was run is not stated. HL: abdomen -> "skin of abdomen" (UBERON:0001416). Healthy: volunteers were 2 elbow + 1 abdomen, not stated which was run -> generic "skin of body" (UBERON:0002097).
Disease: KA = keratoacanthoma (MONDO:0002527); HL = "multiple self-healing squamous epithelioma" (MONDO:0007566, the MONDO entry for MSPC; no MONDO term for the HL lesion itself; the HL is from the MSPC patient but is clinically not a KA, INFERRED mapping); healthy = normal. factor value[disease] repeats these.

## Values left not available / not applicable
- age, sex: only in Supplementary Table S1 (not accessible; Europe PMC page blocked by bot check). not available (human template requires the columns).
- cell type: whole-biopsy lysate, not specified. not available.
- dissociation method, collision energy, precursor/fragment tolerance: not stated in paper; DIA-NN logs/params not deposited (only pg_matrix, unread). not available.
- Modifications: only Carbamidomethyl C fixed (iodoacetamide stated; PX record lists "iodoacetamide derivatized residue"). Variable mods (e.g. oxidation) unknown, not asserted. This is INFERRED from the wet lab, not from a search file.
- Acquisition: DIA (SWATH) stated; MS1 400-1250, MS2 100-2000 m/z stated but ms1 scan range columns omitted.

## Conflicts
- PX record instrument "TripleTOF 5600"; paper says TripleTOF 5600+ (MS:1002584). Paper used (verified in OLS).
- Paper keywords/PX: Quenching step with DTT after IAA noted; reagents recorded as DTT/IAA.

## Validation
parse_sdrf validate-sdrf (--use_ols_cache_only; ontology validation unavailable in env, accessions checked live in OLS) passes for human and ms-proteomics; sdrf_review.py [OK].

## Review status
pending
