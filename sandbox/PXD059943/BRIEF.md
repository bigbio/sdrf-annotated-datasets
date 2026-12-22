# PXD059943 SDRF annotation report

## Study
Pathological changes in extracellular matrix composition orchestrate the fibrotic feedback loop through macrophage activation in Dupuytren's contracture (Heinmae E, Maemets-Allas K, Maasalu K, Vastsjonok D, Klaas M. Int J Mol Sci 2025;26(7):3146; DOI 10.3390/ijms26073146, PMID 40243889, PMCID PMC11988646). The paper cites PXD059943 in Methods 4.2 and the Data Availability statement (verified in PMC full text). University of Tartu.

## Scope, evidence and decisions
sandbox: 40 rows x 33 columns (40 RAW, label free, 1 row per file). Templates: ms-proteomics v1.1.0 + human v1.1.0 (declared on every row). Validation: `parse_sdrf validate-sdrf` once per template (ms-proteomics, human) with --use_ols_cache_only: OK (OLS ontology module not installed, structural only); `sdrf_review.py` prints [OK].

Deposited vs annotated: PX record lists 40 `.raw` files; the deposited `experimentalDesignTemplate.txt` (read from the PRIDE FTP) lists the same 40 names, 20 DD + 20 CTRL, matching the paper (20 DD and 20 control palmar fascia samples). 40 annotated, 0 excluded. Non-raw files not annotated: allSpectra.HCD.FTMS.*.apl (4 peak lists), OTHER.zip, Klaas_peptides_220113.xlsx, Klaas_proteinGroups_220113.xlsx, experimentalDesignTemplate.txt, mqpar.xml.

Design (STATED): surgically excised Dupuytren nodular tissue (DD) vs control palmar fascia from carpal tunnel release patients; decellularised (0.5% SDS/1% Triton X-100, 72 h), lysed in 6 M GdnHCl/Tris/50 mM DTT, TCA/DOC precipitation, 10 mM chloroacetamide, Lys-C then trypsin, 120 min 8-35% gradient, Q Exactive HF, MS 350-1400 m/z, top 12, MaxQuant 2.0.3.0 (PRIDE protocols). DDA inferred from "top 12 most intense peaks" (stated top-N).

Row mapping: source name = Experiment name from experimentalDesignTemplate.txt (e.g. DD_M49NK); assay name = raw file base name; biological replicate 1 (each source is a distinct sample, 40 distinct sources); fraction 1 (the "Fraction" column in the design file is 3 for DD and 1 for CTRL, a MaxQuant matching group, not a fractionation: no fractionation is described); technical replicate 1. M74OK1/M74OK2 and F44NP1/F44NP2 are kept as separate sources because the paper says 20 control samples and 20 control files were deposited.

Ontology terms verified live in OLS: palmar fibromatosis MONDO:0006345 (returned for the query "Dupuytren contracture"); aponeurosis palmaris UBERON:4200041 (definition checked: palmar aponeurosis, i.e. palmar fascia); Q Exactive HF MS:1002523; Lys-C MS:1001309; Chloroacetamide (ClAA) PRIDE:0000600; PRIDE:0000608 DTT, PRIDE:0000627 DDA, MS:1001251 trypsin, UNIMOD:4/35/1 as in prior campaign files.

## Values not available / not applicable and why
- cell type, dissociation method, precursor and fragment mass tolerance: `not available` (not stated in the text I could read; mqpar.xml could not be loaded, see below).
- ancestry, developmental stage, treatment, individual: columns omitted (not stated).

## Stated vs INFERRED
- INFERRED: age and sex. Per-donor age/sex are in paper Supplementary Table S2 (MDPI zip, not readable here). I decoded them from the file/experiment names (M49NK = male, 49 y; F75MB = female, 75 y; F71 = female, 71 y; letters after the age assumed to be donor initials). Plausible (43-88 y, 40 donors) but unconfirmed.
- INFERRED: modifications. The deposited mqpar.xml (PRIDE FTP) timed out on every attempt (upstream timeout in the cloud browser, 6 tries), so the search settings were not read. The protocol says MaxQuant "default settings", so I recorded MaxQuant defaults (Carbamidomethyl C fixed, Oxidation M variable, Acetyl protein N-term variable). Chloroacetamide gives the same +57.021 adduct as UNIMOD:4.
- Disease for controls = `normal` (non-fibrotic palmar fascia, "unaffected by DD"); these patients had carpal tunnel surgery and may have carpal tunnel syndrome, which the paper does not state as a disease.

## Conflicts
- Instrument: PX/PRIDE structured field says Q Exactive (MS:1001911); the PRIDE sample-processing text says "Q Exactive HF". The text value is used (more specific, from submitter). The raw header (Thermo .raw, "Orbi3" in file names) was not range-read here, so unverified.
- PRIDE says "No PTMs are included"; the search presumably used defaults (see above).
- PRIDE organism part = skin (BTO:0001253); tissue is palmar fascia per paper title/methods, so skin was not used.

## Review status
pending (not reviewed). Why sandbox: age/sex decoded from file names, modifications assumed from MaxQuant defaults (mqpar.xml unread), instrument text vs field conflict not resolved from the raw header.
