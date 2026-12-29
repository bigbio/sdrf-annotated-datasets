# PXD022691: BLOCKED (duplicate of an already annotated study)

## Reason
- All 37 raw files of PXD022691 have the same name, byte size and PRIDE SHA-1 checksum as the 37 raw files of PXD027540.
- PXD027540 is already annotated: `datasets/PXD027540/PXD027540.sdrf.tsv` (37 rows).
- The PRIDE records of both accessions cite the same publication (PMID 34522866, doi:10.1016/j.isci.2021.103026). The paper's data availability statement names PXD027540. PXD022691 also lists PXD027540 under `otherOmicsLinks`.

No SDRF, evidence manifest or provenance record was written for PXD022691.

## Sources
- https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD022691/files/all
- https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD027540/files/all
- https://europepmc.org/articles/PMC8426267

## What would unblock it
A maintainer decision that duplicate deposits get their own SDRF. The better route is to improve the PXD027540 annotation.

## Observed problems in the existing PXD027540 SDRF (not changed; for a maintainer)
- Rows carry `comment[label]` = TMT instead of one row per TMT channel. The paper describes two TMT10plex experiments (one LEp, one MEp).
- `source name` values (run_0001, run_0002, ...) do not identify the biological samples, and lineage, age, donor and organism part are `not available`, although the paper reports them at cohort level.
- The paper gives Methylthio (C) and TMT (K, N-terminus) as static modifications and lists deamidation (N, Q) as dynamic. The SDRF lists only Oxidation and Phospho.
- Precursor tolerance is `not available`; the paper states 10 ppm.
- The instrument is Q Exactive (PRIDE field), while the paper says Orbitrap Fusion. Raw headers need to be checked.
