# PXD052488 SDRF annotation report

## Study
Multi-omics characterization of childhood rhabdomyosarcoma (plasma proteomics, Children's Cancer Hospital 57357, Cairo). Paper: Osama et al., Cells 2025, 14(14):1115, doi 10.3390/cells14141115, PMID 40710368 (open access at mdpi.com; its Data Availability statement cites PXD052488, so the PX link is correct).

## Scope, evidence and decisions
sandbox, 392 rows x 35 cols, templates ms-proteomics v1.1.0 + human v1.1.0, label-free (1 row per raw file).

Deposited vs annotated: PX record lists 392 `230612_{Alv|Emb|Ctl}-N-Frac_k.raw` + `Rhabdomyosarcomaproject-15062023.pdStudy`. Groups and counts: Alv-1..18, Emb-1..18, Ctl-1..20, each x 7 fractions (full grid, 392 = 56 x 7). All 392 raws annotated; the pdStudy is a search output, not a run. The complete grid was INFERRED from the file-name pattern plus FTP index length (about 393 rows); individual names were not diffed one by one.

Sample/group mapping: Alv = alveolar RMS (ARMS), Emb = embryonal RMS (ERMS), Ctl = healthy control. INFERRED from file-name tokens (paper defines ARMS/ERMS/healthy plasma but never maps file codes). source name = file code (e.g. Alv-3); biological replicate = the number; fractions 1-7 = comment[fraction identifier].
Instrument Orbitrap Fusion Lumos (MS:1002732; PX record and paper Methods agree; raw header not read). DDA, HCD 30% NCE, MS1 400-1800, trypsin, DTT/IAA, high-pH RP into 7 fractions (paper 2.2.2-2.2.4). Plasma, albumin-depleted (Pierce kit) -> depletion = `depletion` on all rows.
Search (paper 2.4.1, PD 2.4 Sequest HT, 20 ppm / 0.5 Da): Carbamidomethyl C fixed; Oxidation M, Acetyl protein N-term, Acetyl K, "pyrrolidone from carbamidomethylated C (-17.03)" variable. The last was mapped to UNIMOD:385 Ammonia-loss (TA=C), INFERRED from the stated mass.
Accessions verified live in OLS: MONDO:0009994 alveolar rhabdomyosarcoma, MONDO:0009993 embryonal rhabdomyosarcoma, UBERON:0001969 blood plasma, MS:1002732, UNIMOD:385. Other terms (UNIMOD 1/4/35, PRIDE:0000564/608/599/627, MS:1000422, MS:1001251) reused from validated prior files.

## Not available / not applicable
age and sex: not available (paper gives only group-level information; patients are under 18, controls unspecified, so developmental stage is omitted). No treatment/clinical columns, no per-sample staging.

## Stated vs INFERRED, conflicts
- CONFLICT: paper reports ARMS n=17, ERMS n=18, controls n=18; deposit has Alv 18, Emb 18, Ctl 20 file codes. Not resolvable from the sources checked; all deposited runs annotated from file names. The extra Alv/Ctl codes may be replicates, excluded samples or different numbering.
- Fraction 7 is stated to be the albumin-eluate fraction (injected as fraction 7); depletion is kept as `depletion` for all rows, so fraction 7 may be mislabeled.
- Deposited `.pdStudy` (618 KB) could not be opened from here (no shell network), so search modifications come from paper prose, not the deposited search. PRIDE says "No PTMs are included", which contradicts the paper.
- Pre-chemotherapy sampling, head and neck (parameningeal), stage III/IV patients are not encoded per sample.

## Validation
parse_sdrf validate-sdrf (--use_ols_cache_only) for ms-proteomics and human: no errors (ontology checks skipped, OLS dependencies absent); sdrf_review.py: [OK].

## Review status
pending
