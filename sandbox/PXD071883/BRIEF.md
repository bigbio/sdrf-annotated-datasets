# PXD071883 SDRF annotation report

## Study
Proteomic profiling of frozen and lyophilized bovine milk-derived extracellular vesicles using LC-MS/MS (Mousavi et al., Cells 2026 15(1):18, "Milk-Derived Extracellular Vesicles Protect Bovine Oviduct Epithelial Cells from Oxidative Stress", PMID 41511305, PMC12785857, doi 10.3390/cells15010018). Paper verified to cite PXD071883 in its Data Availability statement (via PMC text).

## Scope, evidence and decisions
sandbox, 8 rows (8 RAW x label-free). Deposited: 8 RAW (FW_1-4, LW_1-4), 240906_Fazeli_Subhashini_FW_LW_proteinGroups.xlsx (MaxQuant output, not opened), checksum.txt; file list re-derived from PRIDE v3 files/all (all entries carry PXD071883) and the PX record. All 8 RAW annotated.

Templates: ms-proteomics + vertebrates (v1.1.0). Label-free DDA, Q Exactive HF (PRIDE record and submitter protocol agree; RAW header not read), HCD NCE 26, MS1 350-1400 m/z, MaxQuant 2.2.0.0 (Bos taurus UniProt): carbamidomethyl C fixed, Met oxidation and protein N-term acetyl variable (stated in the PRIDE data protocol; deposited mqpar/parameters not available, only a proteinGroups.xlsx). DTT/chloroacetamide stated (PRIDE:0000600; search still declares Carbamidomethyl UNIMOD:4). Digestion Lys-C 1:100 then dimethylated trypsin 1:50; only Trypsin recorded in the single cleavage column (Lys-C pre-digestion noted here).

Storage groups: FW = frozen at -80 C, LW = lyophilized. This mapping is INFERRED from file-name suffixes (the paper states 4 samples per group, frozen vs lyophilized, but never uses FW/LW codes; no deposited sample table). Replicates 1-4 taken from the file suffix (INFERRED biological replicates; paper reports n=3 milk batches for the EV work, so the 4 proteomic samples per group do not map clearly onto batches).

## Values left not available / not applicable
- disease, developmental stage, strain or breed, sex: not available (cow milk from commercial pasteurized low-fat milk; no per-sample facts stated).
- cell type: not applicable (EV isolate from milk).
- precursor/fragment mass tolerance: not available (MaxQuant "all other parameters default", no values deposited).
- Organism part milk = UBERON:0001913 (verified OLS); organism Bos taurus NCBITaxon:9913 (verified OLS); Lys-C not used (single column); PRIDE:0000600 verified OLS.

## Conflicts
PRIDE PTM list (hydroxylation, acetyl, iodoacetamide-derivatized) vs protocol (oxidation, acetyl, carbamidomethyl/chloroacetamide): protocol followed. Raw file name token "Orbi3" not checked against header.

Validation: parse_sdrf validate-sdrf --use_ols_cache_only passes (OLS-dependent checks skipped, ontology deps not installed); sdrf_review.py [OK].

## Review status
pending
