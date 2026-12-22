# PXD045587 SDRF annotation report

## Study
The proteome of dinoflagellate symbionts (Durusdinium trenchii) during symbiosis establishment in a model cnidarian (PRIDE title). Submitter C. Oakley / lab head S. Davy, Victoria University of Wellington. Paper actually citing the PXD: Mashini A et al., "Proteomes of native and non-native symbionts reveal responses underpinning host-symbiont specificity in the cnidarian-dinoflagellate symbiosis", ISME J 2024, doi 10.1093/ismejo/wrae122, PMC11473927 (Data availability: PXD045585 = Breviolum minutum, PXD045587 = D. trenchii). The PX record itself links only the PXD DOI, not this paper; the paper was found by Europe PMC search and cites the accession.

## Scope, evidence and decisions
Status: sandbox. 13 rows (13 raw files, label-free, no fractionation), 32 columns, template ms-proteomics v1.1.0.

Deposited vs annotated: checksum.txt in the PRIDE FTP folder lists exactly 13 raw files (Amir_D101-D106, Amir_D1141-D1147), identical to the 13 filePaths in the deposited MaxQuant mqpar.xml (D1a_1-1-21_mqpar.xml). All 13 annotated; none excluded. Other deposited files (proteinGroups.txt, summary.txt, mzTab, mqpar, fasta, ~300 .apl peak lists) are not raw runs. PX JSON confirms Amir_D103.raw and Amir_D1144.raw as raw.

Run-to-sample mapping (INFERRED): no deposited sample sheet exists. The paper states D. trenchii was sampled only at Week 0 (six free-living cultures) and Week 14 (n = 7 anemone pools). Raw names D101-D106 (6) and D1141-D1147 (7) match those counts exactly, so D10x = Week 0 free-living replicate x and D114x = Week 14 in-hospite replicate x. The reading "D1" = D. trenchii, "0"/"14" = week is a naming inference; replicate order within a group is also an arbitrary numbering from file suffix. Source names are synthetic labels (D_trenchii_free_living_week0_repN, D_trenchii_in_Aiptasia_week14_repN).

Values: organism Durusdinium trenchii (NCBITaxon:1381693 verified in OLS; matches PX species). Material type "cell" (symbiont cells isolated from host by centrifugation / deoxycholate wash). Sampling time "0 week"/"14 week" (also the factor value). Instrument Orbitrap Fusion Lumos MS:1002732 (PX record and paper agree; raw headers not read). DDA, HCD, trypsin (paper; mqpar says Trypsin/P). MaxQuant 1.6.17.0 (mqpar): fixed Carbamidomethyl (C); variable Oxidation (M), Acetyl (Protein N-term); precursor main search 4.5 ppm; fragment ITMS 0.5 Da (apl files are HCD.ITMS). MS1 range 375-1599 m/z (paper). Reduction: 1% beta-mercaptoethanol, 85 C 20 min (paper; PRIDE:0000610 verified in OLS).

## Left not available / not applicable
- alkylation reagent: not available (paper lists carbamidomethyl-Cys as search modification but never names the reagent).
- collision energy: not available (not stated).
- fractionation method: not applicable (no fractionation described; mqpar fractions all 1).
- organism part, cell type, disease: not applicable (isolated unicellular algal symbionts, no disease).
- Not annotated: developmental stage, strain (Ap2 strain per paper, no licensed column in ms-proteomics only), growth condition columns (not licensed by ms-proteomics). Culture detail (f/2 medium, 25 C, 12:12 light) stated in paper but has no licensed column here.

## Conflicts
- PRIDE modifications field says "No PTMs"; search used the three mods above (mqpar wins).
- PX record has no linked paper; paper identified independently (see Study).
- The PX description says the same pipeline was applied to B. minutum in PXD045585 (separate entry, not annotated here).

## Review status
Review: pending (producer self-check only: parse_sdrf validate-sdrf --template ms-proteomics clean; sdrf_review.py [OK]; OLS cache not installed, so accessions were verified live via OLS web API, UNIMOD/MS/PRIDE accessions copied from prior campaign files).
