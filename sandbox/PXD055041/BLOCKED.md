# PXD055041 — BLOCKED

`PXD055041` ([archive record](https://www.ebi.ac.uk/pride/archive/projects/PXD055041)) is held in `sandbox/PXD055041/` (CI-exempt) because required SDRF metadata cannot be truthfully established from public sources without fabrication, and is not ready for contribution to `datasets/`.

## Reason

Run-to-fraction and complete-series technical-replicate design cannot be verified from any public source without depositor confirmation, and ms-proteomics@2.0.0 + sdrf-tools build cannot encode all 8 deposited RAW files for this single pooled BBMV biological specimen without fabricating unverified design metadata. Specifically: (1) Lanzaro et al. (2024, DOI 10.3389/fphys.2024.1484489, Methods 2.4/2.8, Results 3.4, Fig. 5) and Lanzaro's 2025 UFRJ Master's thesis (http://hdl.handle.net/11422/28864, Sections 3.5/3.9/4.4) establish one pooled midgut BBMV preparation (N = 200 fifth-instar Anticarsia gemmatalis larvae) from which two Cry1Ac-binding SDS-PAGE bands (~110 kDa and ~65 kDa) were excised and analyzed together (while thesis Section 3.5 also notes splitting pellet P3 with 0.1% CHAPS into S4 and P4). (2) The deposited Proteome Discoverer 2.1 search file (APN_AmostrasGel_Marina_Maio2024_DatabaseAgemmatalis.msf) searched 14 RAW files across 6 undocumented ML codes (ML1-ML6) with empty ReplicateLevels/Factors, of which only 8 RAW files across 5 ML codes (ML1, ML2, ML4, ML5, ML6) were deposited in PRIDE; 6 searched RAW files (QE_000199_Luis_ML2_1.raw, QE_000202_Luis_ML3_1.raw, QE_000203_Luis_ML3_2.raw, QE_000206_Luis_ML6_2.raw, QE_000208_Luis_ML4_1.raw, QE_000214_Luis_ML5_1.raw) are absent from PRIDE. (3) Thermo RAW headers verify 5 autosampler vials (B6=ML1 [3 runs], B2=ML2 [2 runs], B5=ML4 [1 run], B7=ML5 [1 run], B4=ML6 [1 run]) and two distinct EASY-nLC gradient methods, but neither the RAW headers, MSF, Supplementary Table S2 (F1-F14), paper, nor 99-page thesis map ML1-ML6 to physical SDS-PAGE fractions or confirm same-vial injection ordinals across the 6 undeposited runs (notably both QE_000214 and QE_000215 end in ML5_1). (4) Because ms-proteomics@2.0.0 requires a positive integer comment[fraction identifier] (no 'not available'/'not applicable' allowed) and sdrf-tools build/structure require unique (source name, biological replicate, technical replicate, fraction identifier, label) coordinates while forbidding partial or placeholder technical replicates, omitting unverified fraction/replicate numbers fails build (duplicate coordinates on Agemmatalis_midgut_BBMV_pool), whereas any buildable encoding would fabricate either unverified physical gel fractions (failed by independent adversarial review Finding 1), unverified injection ordinals for 5 runs with missing paired files (failed by Finding 2), or multiple distinct source names contradicting the single pooled BBMV biological specimen and verified same-vial injections (B6 x3, B2 x2) under SDRF v2.0.0 section 9.2. Candidate for sandbox/ pending depositor confirmation from Luis Felipe Ramos / Danielle Oliveira / Marina Dutra Lanzaro of (a) the ML1-ML6 / vial-to-gel-band/subfraction crosswalk and (b) vial/injection provenance (or PRIDE deposition) of the 6 missing RAW files.

## Public Sources Checked

- https://www.ebi.ac.uk/pride/archive/projects/PXD055041
- https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD055041/files/all
- https://doi.org/10.3389/fphys.2024.1484489
- https://pmc.ncbi.nlm.nih.gov/articles/PMC11554492/
- https://pubmed.ncbi.nlm.nih.gov/39534858/
- https://doi.org/10.3389/fphys.2024.1484489.s001
- https://doi.org/10.3389/fphys.2024.1484489.s002
- http://hdl.handle.net/11422/28864
- https://pantheon.ufrj.br/server/api/core/bitstreams/af4533cb-bfb9-4eea-954f-71c9e7c4b723/content
- https://www.ncbi.nlm.nih.gov/bioproject/PRJNA387150
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2025/05/PXD055041/APN_AmostrasGel_Marina_Maio2024_DatabaseAgemmatalis.msf
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2025/05/PXD055041/QE_000200_Luis_ML2_2.raw
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2025/05/PXD055041/QE_000205_Luis_ML6_1.raw
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2025/05/PXD055041/QE_000209_Luis_ML4_2.raw
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2025/05/PXD055041/QE_000211_Luis_ML1_1.raw
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2025/05/PXD055041/QE_000212_Luis_ML1_2.raw
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2025/05/PXD055041/QE_000215_Luis_ML5_1.raw
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2025/05/PXD055041/QE_000217_Luis_ML2_3.raw
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2025/05/PXD055041/QE_000219_Luis_ML1_3.raw

## Files

- `sandbox/PXD055041/BLOCKED.md` — this note
- `sandbox/PXD055041/PXD055041.evidence.json` — local draft artifact, preserved for reference only
- `sandbox/PXD055041/PXD055041.provenance.json` — local draft artifact, preserved for reference only
- `sandbox/PXD055041/PXD055041.sdrf.tsv` — local draft artifact, preserved for reference only
