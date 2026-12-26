# PXD004082 - BLOCKED (no run-to-group map)

54 Q Exactive HF .raw files (preterm pig plasma), label-free, MaxQuant 1.5.3.30.

Why no SDRF: the study compares NEC / suspected-sepsis pigs (13) with controls (15), but no source maps a run to a pig, group or disease.

Tried:
- PRIDE record and protocols; file list.
- Publication (PMID 28714327, doi:10.1177/1753425917719995): abstract only; Europe PMC has no open full text or supplement; publisher host unavailable.
- Deposited MaxQuant zips (MaxQuanttxtDM: 13 runs 534-571; MaxQuanttxtHMF: 15 runs 201-252; MaxquanttxtAB: 26 runs 1-49): summary.txt, parameters.txt, proteinGroups.txt headers. Experiment names are bare numbers.
- Thermo raw headers (1.raw, 201.raw, 534.raw): only a vial-like code (RE1, RG8, RE2), no group.

The DM/HMF counts (13, 15) equal the paper's group sizes, but DM/HMF/AB are not defined anywhere and using the counts would be guessing. The 54 runs also exceed the 28 pigs in the record.

Unblock: a run-to-pig/group table from the submitter (A. Stensballe) or the full paper/supplement.

Known technical values: Trypsin (MaxQuant: Trypsin/P specificity), Carbamidomethyl (C) fixed, Oxidation (M) and Protein N-term Acetyl variable, FTMS MS/MS 20 ppm.
- Rechecked 2026-12-26 against the PMC open-access bucket: PMID 28714327 has no PMC record.
