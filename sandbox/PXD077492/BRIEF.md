# PXD077492 SDRF annotation report

## Study
LC-MS/MS analysis of peptide methionine sulfoxides stereoisomers (IBRA Bucharest, Munteanu lab). Paper: Stanescu et al., Anal Bioanal Chem 2026, PMID 42065779, DOI 10.1007/s00216-026-06507-0 (closed access, no PMCID; full text NOT read; Springer fetch was blocked). PX record lists human + mouse; the samples are synthetic tyrosinase-epitope peptide standards (YMDGTMSQV-type), not biological material.

## Scope, evidence and decisions
sandbox: 94 rows x 21 cols, one row per deposited RAW (94 RAW re-derived from PROXI JSON + PRIDE FTP listing; 20 further Skyline files .sky/.skyd/.skyl/.sky.view are not runs). Label-free; ms-proteomics template only (no organism template: no biological organism applies).

Stated (deposited Skyline TyrPeps.sky, 24.1): instrument LTQ Orbitrap Velos Pro (per-RAW instrument_info; PX field says LTQ Orbitrap Velos, MS:1001742 - overridden; OLS term Orbitrap Velos Pro MS:1003096), PRM, Orbitrap MS1 60000 / MS2 7500 res, trypsin set in Skyline (peptides are synthetic, no digestion stated), Oxidation (M) UNIMOD:35 explicit on peptide Met (the analyte is the Met sulfoxide). Carbamidomethyl C is in Skyline settings but peptides contain no Cys, so not annotated.

INFERRED (not stated anywhere I could read): file-name tokens stdFMD/FMN/YMD/YMN/YMD_T-V = five standard peptide variants; M2A/M2B = the two 2D-HPLC-CD collected stereoisomer fractions (factor value); runNN = repeat injections of the same standard (technical replicate = run number, biological replicate 1). Exact peptide sequences per code and the meaning of "T-V" and "50 pg on column" were not confirmed (50 pg on column is in every file name but not annotated as a mass column).

## Values left not available / not applicable
- organism, organism part, disease, cell type = not applicable (synthetic peptides).
- cleavage agent = not applicable (no digestion of standards; Skyline's trypsin is a default).
- collision energy / dissociation method = not available (Skyline filter mentions CE 30 but fragmentation type not stated; paper unread).
- label = label free sample; fraction identifier = 1 (the M2A/M2B split is the factor, not fractionation).

## Deposited vs annotated
94 RAW deposited, 94 annotated. Per code A/B: FMD 8/9, YMD_T-V 9/9, YMN 9/10 (no M2A run07 deposited), FMN 10/10, YMD 10/10.

## Conflicts
PX instrument LTQ Orbitrap Velos vs Skyline raw metadata LTQ Orbitrap Velos Pro: raw-derived value used. Validation: parse_sdrf (ms-proteomics, OLS offline: structural only) OK; sdrf_review.py [OK].

## Review status
pending
