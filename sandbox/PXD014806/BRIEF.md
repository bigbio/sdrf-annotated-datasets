# PXD014806 SDRF annotation report

## Study
Comparison of Protein Expression During Early Phases of Limb Regeneration Between Regeneration-permissive and Regeneration-deficient Axolotl (Ambystoma mexicanum, NCBITaxon:8296). Paper: Sibai M et al., Biochem Biophys Res Commun 2019, PMID 31767146, DOI 10.1016/j.bbrc.2019.11.118. Paywalled, no PMCID, not in Europe PMC full text: Methods NOT read. The PX record links this paper (publication pending at first release, updated 2020-01-14); the paper text could not be checked for citing PXD014806.

## Scope, evidence and decisions
sandbox: 72 rows x 35 cols, label-free, 1 row per deposited raw file. Templates: ms-proteomics v1.1.0 + vertebrates v1.1.0.

Deposited vs annotated: PRIDE FTP (2019/11/PXD014806) holds 72 `211018_{M|N}_*.raw.zip` Waters raw archives (+ mzid.gz, derived mgf, README.txt). All 72 annotated; none excluded. Raw files were not opened (zipped, 6-9 GB each).

STATED: species; instrument SYNAPT G2-Si + ACQUITY UPLC (PX/PRIDE); neotenic vs metamorphic axolotls, time points day 0/1/4/7 post-amputation (abstract/title); FASP, DTT/IAA, trypsin 1:50, 18 h; Progenesis QI v4.0 search (fixed carbamidomethyl C; variable oxidation M, deamidation N/Q; 1 missed cleavage); low/elevated energy thresholds (MSE-type acquisition).

INFERRED (reason for sandbox):
- Run-name key from file names only (no key deposited, paper unread): M = metamorphic, N = neotenic; D0/D1/D4/D7 = days post-amputation; DO1/D02/D03 = day 0 animals 1/2/3; D4_a_i and D7_a_i = animal a, injection i; last digit = technical replicate (injection).
- Day 1 naming is irregular: D1_1, D1_2, D1_3 are taken as animal 1 injections 1-3, D1_2_1..3 as animal 2, D1_3_1..3 as animal 3. Alternative readings exist; reviewer should attack this.
- Animal = biological replicate (3 per group), source names are per stage/day/animal.
- Day 0 = tissue at time of amputation (baseline); treatment text "limb amputation; sampled N days post-amputation" is built from that.
- Acquisition = DIA (PRIDE:0000450) from "low/elevated energy" Progenesis settings (MSE); PRIDE experiment type says "Top-down proteomics", which is wrong for tryptic digests and was ignored.
- Modifications taken from the PRIDE data-processing text, not from the deposited mzid (not opened); deamidated UNIMOD:7 listed as variable N,Q.
- organism part = limb for all rows (PX lists limb and blastema; later time points are blastema tissue, not resolved per row).
- disease = normal (healthy animals, no disease stated); stage values "neotenic"/"metamorphic" are free text, no ontology term chosen.
- comment[data file] uses the deposited `.raw.zip` names (Waters .raw folders are zipped); no unzipped names invented.

## Values left not available / not applicable
- cell type, strain, sex: not available (not in PX/PRIDE text; Methods unread).
- dissociation method, collision energy, precursor/fragment tolerance: not available (not stated; ramp CE/MSE settings not in record).
- fractionation: none stated, fraction identifier = 1.
- Verified live in OLS: NCBITaxon:8296, UBERON:0002101 (limb, not used as accession since characteristics are bare labels), MS:1002726.

## Conflicts
PRIDE experiment type "Top-down proteomics" vs tryptic bottom-up digest: ignored. PX `modifications` lists Acetyl, Ammonia-loss, Dehydrated too; the processing text lists only 3 mods; the 3 stated were used.

Validation: parse_sdrf validate-sdrf (ms-proteomics, vertebrates, structural only, OLS deps absent) pass; sdrf_review.py [OK].

## Review status
pending.
