# PXD055480 SDRF annotation report

## Study
Identification of factors involved in the adaptation to superoxide stress in pathogenic Leptospira (Huete et al., mBio 2025;16(8):e00645-25, "Revisiting oxygen toxicity: evolution and adaptation to superoxide in a SOD-deficient bacterial pathogen", PMID 40698983, PMC12345160, DOI 10.1128/mbio.00645-25). The paper's Data Availability section cites PXD055480 for "WT strain untreated versus treated with paraquat" (linked paper verified).

## Scope, evidence and decisions
sandbox, 24 rows x 33 cols, template ms-proteomics v1.1.0 (bacterium; no organism template applies; no cell-lines).

Deposited-vs-annotated: PROXI record (page checked = PXD055480) lists 24 raw files (Untreated/10uM_Paraquat/50uM_Paraquat, replicates 1-4, each as X.raw and X_1.raw), 12 PatternLab-style search-output .txt (one per replicate, 1-4, not per raw file), and the FASTA. All 24 raw files annotated; the 12 .txt and FASTA are not raw runs. Raw count derived from the PROXI file list, not from cached counts. PRIDE FTP/API not opened (browser capacity).

STATED: L. interrogans serovar Manilae strain L495 (NCBITaxon:214675, verified in OLS); four independent biological replicates of exponential WT cultures incubated with or without 10 uM and 50 uM paraquat for 60 min at 30 C (growth in EMJH); in-gel digestion (10 mM DTT, 55 mM IAA, trypsin 1:50); UltiMate 3000 + Q Exactive Plus, top-12 DDA, MS1 200-2000 m/z, HCD NCE 25/30/35; "each peptide sample was injected twice as technical replicates"; PatternLab V search, 40 ppm precursor, variable Met oxidation, Cys dioxidation, Cys trioxidation, Cys carbamidomethylation (UNIMOD 35/425/345/4, verified), max 2 missed cleavages; label-free spectral counting.

INFERRED: (1) X_N.raw vs X_N_1.raw = injection 1 vs 2 (technical replicate 1/2) from the "injected twice" sentence plus naming; (2) the number N in the file name = biological replicate N (consistent with 4 replicates per arm, but no sample sheet states it).

Values: fragment tolerance = not available (only resolution 17,500 stated; no tolerance); carbamidomethyl marked Variable because the search declared it variable (paper Methods only; deposited search outputs .txt were not opened); disease/organism part/developmental stage = not applicable (cultured bacteria). Fraction = 1 (gel band, not fractionated). Strain written as "L495".

PX record conflicts: PX modifications list (MOD:00267, 00425, 00460, 00397) vs paper; the SDRF follows the paper (UNIMOD).

## Review status
pending
