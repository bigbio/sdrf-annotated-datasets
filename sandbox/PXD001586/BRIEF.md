# PXD001586 SDRF annotation report

## Study
Pathogen or enemy release in invasive wasps? Lester et al. 2015, PLoS One 10(3):e0121358, doi 10.1371/journal.pone.0121358, PMID 25798856, PMC4370511 (Methods name PXD001586, so the PX-linked paper is the right one). Submitter Danyl Mclauchlan / Phil Lester, Victoria University of Wellington.

## Scope, evidence and decisions
sandbox: 159 rows x 36 cols, label-free, templates ms-proteomics + invertebrates.

Design (STATED, paper Methods): 20 worker wasps per country (Argentina, Belgium, New Zealand, England) were pooled and crushed into ONE sample per country; each sample run on an SDS-PAGE lane cut into 20 slices (= fractions 1-20); every slice analysed by LC-MS/MS in duplicate. LTQ XL Orbitrap (PX says "LTQ Orbitrap"), CID NCE 35%, MS1 200-1850, 10 ppm / 0.5 Da, DTT/IAA, trypsin; Mascot: carbamidomethyl C fixed; N-term acetyl, N-term carbamyl, N-term Gln->pyro-Glu, Met oxidation variable. Organism Vespula vulgaris, NCBITaxon:7454 (verified in OLS).

Deposited vs annotated: the PX file list holds 160 expected raw (4 countries x 20 slices x 2 runs) but lists 159 .raw plus 160 Mascot .dat. Every .raw in the list is annotated (159 rows, 1 raw = 1 row). Wasp_AR_20_131205212036.raw is NOT in the PX list (only its .dat is); I read the list manually, so re-check. The PRIDE FTP listing timed out twice, so the list could not be cross-checked there, and no raw headers were read (instrument, scan range, CE taken from the paper).

Not available / not applicable: strain or breed, sex (workers; sex not stated, not inferred), material type = not available; disease = not applicable (healthy field wasps, nothing stated). Organism part "whole body": paper says whole wasps were crushed with gut contents kept (stated); no UBERON term attached.

## Stated vs INFERRED (reviewer: attack these)
1. Prefix to country: AR = Argentina, NZ = New Zealand, UK = England are clear; EU = Belgium is INFERRED by elimination.
2. Technical replicate: each slice has two raws, `Wasp_X_n_<timestamp>.raw` and `Wasp_X_n.raw`. Paper says duplicate runs but not which file is which. I assigned timestamped = replicate 1, plain = replicate 2 (INFERRED; they could be identical copies). The file number n (1-20) is taken as gel slice order (file number = fraction, INFERRED).
3. One pooled biological replicate per country (stated: pooled, four samples).
4. Instrument: paper "LTQ XL Orbitrap" mapped to LTQ Orbitrap XL MS:1000556.
5. PX modification list (carbamoyl, acetyl, hydroxyl, IAA) vs paper: paper used; Mascot .dat/search params not opened.

## Validation
parse_sdrf (structural only, OLS deps absent), per template ms-proteomics and invertebrates, and sdrf_review.py: OK.

## Review status
pending
