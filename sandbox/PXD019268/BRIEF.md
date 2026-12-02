# PXD019268 SDRF annotation report

## Study
Rubisco acetylation stoichiometry in Arabidopsis thaliana (O'Leary et al., Biochem J 2020, PMID 32959870, PMC7557146, DOI 10.1042/BCJ20200413). The paper's Europe PMC record carries PXD text-mined accessions; Methods match the deposit (Orbitrap Fusion, MaxQuant 1.6.7.0, D3-acetyl arm).

## Scope, evidence and decisions
Annotated 12 rows = 12 deposited RAW files (label-free, 1 row per file), split into two SDRF files because the search modifications differ:
- `PXD019268-d3acetyl.sdrf.tsv` (4 rows): Rubisco_{Day1,Day2,Night1,Night2}_D3acetyl.raw. Chemical acetylation with acetic anhydride-d6 (3 rounds), DTT/IAA, trypsin. Mods from deposited mqparD3.xml: CAM fixed, Ox(M), Acetyl(K), "Heavy D3 Acetyl (K)" variable (= UNIMOD:56 Acetyl:2H(3), checked in OLS).
- `PXD019268-gel.sdrf.tsv` (8 rows): BO_{RBL,RBS}_{Day1,Day2,Night1,Night2}.raw. SDS-PAGE bands of Rubisco large (RBL) and small (RBS) subunit, in-gel DTT/IAA, trypsin. Mods from deposited mqpar2.xml: CAM fixed, Ox(M), Acetyl(K) variable.
Both: Col-0, leaf, 10-week-old rosettes, harvested 8 h into light (Day) or 4 h into dark (Night), short-day 8/16 h; Orbitrap Fusion DDA; Trypsin (Trypsin/P in mqpar), 3 missed cleavages (5 in D3 search), main search tolerance 4.5 ppm (mqpar).
Templates: ms-proteomics + plants (declared on every row of each file). Validated with parse_sdrf (structural only; OLS deps not installed in this shell, terms checked live in OLS) and sdrf_review.py [OK] on both files.
Deposited-vs-annotated: 12 RAW deposited (4 D3acetyl, 4 BO_RBL, 4 BO_RBS) = 12 annotated; MaxQuant text outputs and 2 mqpar files are not runs.

## Mapping evidence
Deposited names match the Day 1/Day 2/Night 1/Night 2 experiment names in both mqpar files (mqpar raw paths have different instrument-side names, e.g. BO_RBL_NOV... = Day 1; the experiment names in the same file give the mapping). Source name = prepared sample (replicate x time x arm).

## Values left not available / not applicable
- disease, treatment (gel arm): not applicable (healthy untreated plants; gel arm has no stated treatment).
- dissociation method, collision energy, fragment mass tolerance: not available (not in Methods; fragment tolerance not read from mqpar).
- fractionation method: not applicable (mqpar fraction numbers 1/5 are MaxQuant slots, not fractionation; fraction identifier 1).
- Mascot parameters in paper (5 ppm / 0.6 Da) are a parallel search on .mgf, not used.

## Stated vs INFERRED
- Stated: organism, ecotype, age, harvest times, growth conditions, instrument, DTT/IAA, trypsin, search mods.
- INFERRED: that Day1/Day2/Night1/Night2 are independent biological replicates (the paper does not state replicate counts explicitly; Table 2 lists Day 1, Day 2, Night 1, Night 2); the same replicate in the three arms is given distinct source names (different aliquot/processing); "rosette growth stage" for 10-week-old rosettes; leaf = rosette leaves; 4.5 ppm used as precursor tolerance.
- Warning: characteristics[sampling time] does not match the number_with_unit pattern ("8 h into the light period"); kept because "8 hour" vs "4 hour" would lose the light/dark meaning.

## Review status
pending
