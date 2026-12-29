# PXD054404 — BLOCKED (preservation DRAFT only, NOT for datasets/)

Status: **BLOCKED / DRAFT** — preserved under `sandbox/PXD054404/` only. Do not submit to
`datasets/` and do not treat as independently reviewed or approved.

## Blocker

The deposit is five TMT 11-plex plexes × nine high-pH fractions (45 raw files; 5 MaxQuant
experiment blocks × 11 reporter channels = 55 channels), but **no channel-to-sample map exists
in any available source**. The SDRF therefore uses explicit unmapped placeholder source names
for every raw run × channel; these are structural placeholders, **not biological sample
identities**, and no factor value columns are defined.

### Placeholder convention

For each deposited raw file stem `<run>` and channel number `N` = 1..11:

```text
source name = UNMAPPED_<run>_TMT11_channel_N
```

Channel-number-to-label mapping (TMT11plex; bare labels required by `sdrf-tools build`):

| N | comment[label] |
|---|---|
| 1 | TMT126 |
| 2 | TMT127N |
| 3 | TMT127C |
| 4 | TMT128N |
| 5 | TMT128C |
| 6 | TMT129N |
| 7 | TMT129C |
| 8 | TMT130N |
| 9 | TMT130C |
| 10 | TMT131N |
| 11 | TMT131C |

- 45 raw files × 11 channels = **495 rows**; 34 columns.
- `comment[fraction identifier]` is the fraction token (1–9) parsed from each deposited raw
  filename (`_G1_<1-9>` / `_g2_<1-9>` … `_g5_<1-9>`); 5 files × 11 channels = 55 rows per fraction.
- No `characteristics[biological replicate]`, no `comment[technical replicate]`, no
  `factor value[...]` columns: placing `1` or a factor without the channel map would fabricate
  design information.
- Mapping-dependent `characteristics[sex]` and `characteristics[disease]` are `not available`.
- `characteristics[organism]` = `Mus musculus`; `characteristics[organism part]` = `lung`;
  `characteristics[cell type]` = `pulmonary alveolar type 2 cell` (CL:0002063 official label;
  paper says type II pneumocyte); `characteristics[developmental stage]` = `adult` (6-week-old
  mice at start, cohort-level evidence); `characteristics[strain or breed]` = `A/J` (free text;
  parse_sdrf emits a non-blocking NCBITaxon warning).
- Templates: `ms-proteomics@2.0.0` + `vertebrates@1.1.0` (mouse).
- `comment[chromatography duration]` = `not available`: required value is observed max−min finite
  spectrum RT across all MS levels, not a programmed gradient; observed span was not computed
  (raw files ~1 GB each; prideqc unavailable). Programmed gradients conflict (paper 90 min vs raw
  method 151 min).

## Exhausted channel-map ladder (details in `evidence/CHANNEL_MAP_LADDER.md`)

1. **2024 paper** (Han et al., Int J Mol Sci 2024, 25:9365, PMC11394788; `evidence/manuscript.txt`)
   and its 11-page supplement (`evidence/supp_2024_ijms-3148586.pdf`): no channel map; supplement
   only Tables S1/S2 and Figures S1–S7.
2. **2025 companion LPS paper** (Fernandez et al., Int J Mol Sci 2025, 26:4692, PMC12112469;
   `evidence/paper_2025_lps.txt`) and 6-page supplement (`evidence/supp_2025_lps_ijms-3602751.pdf`):
   no channel map; PRIDE references only the 2024 paper.
3. **PRIDE files/all** (`evidence/pride_files_all.json`, 47 entries): 45 raw files, `proteinGroups.txt`
   (no sample/experiment names; all 11 channels in all 5 experiment blocks non-zero), and legacy
   `CSanimalstudy.sdrf.tsv.txt` (lesSDRF v0.1.0, 45 rows one per raw file, generic
   `comment[label]=TMT`, five plex-level source names including `LPS-exposed male, female mice`
   for G1, legacy filenames `AS_g1_*.raw` not matching deposited `AnimalStudy_TMT11plex_G1_*.raw`).
   No MaxQuant `mqpar.xml` / experimental design / parameter file deposited.
4. **Europe PMC/BioStudies/MDPI**: same supplement only; BioStudies S-E11394788 not found.
5. **GEO**: GSE275545 (72 sequencing samples) and GSE275769 (36 sequencing samples) are
   RNA-seq/RRBS/oxRRBS only; no proteomics channel map. No repository link/code found (GitHub
   repos 0, figshare [], DuckDuckGo 0; Zenodo API HTTP 403).
6. `sdrf-tools channel-evidence PXD054404` timed out twice (exit 2, then exit 124 after 150 s).

## Conflicts and missing search configuration

- **Two studies / G1 vs g2–g5**: PRIDE title/description mention LPS and ETS, but references list
  only the 2024 ETS paper; the PRIDE design file labels G1 `LPS-exposed male, female mice` and
  g2–g5 as ETS groups. Which plex/channel belongs to which study/sample is unresolved. The 2024
  paper describes 36 ETS samples (3 exposure arms × 2 treatments × 2 sexes × n=3); the 2025 LPS
  paper adds LPS/PBS groups. Mapping all 55 channels to samples is not documented.
- **Acquisition (all 45 raw headers range-read 0–1048575 bytes each;**
  `evidence/raw_header_all45_summary.json`):
  - Headers (all 45): method `TMT11plex_2h_gradient_Nov2020.meth`, duration 151 min, MS1 120K /
    400–1400 m/z, MS2 50K, isolation 0.7 m/z, HCD, CE 38%, max IT 50/120 ms, Cycle Time DDA.
  - 2024 paper: 90 min gradient, MS1 70,000 / 300–2000 m/z, MS2 30,000, isolation 2.0 m/z, NCE 30,
    max IT 30/50 ms.
  - SDRF uses raw-header values for `comment[collision energy]` = `38 NCE` and
    `comment[ms1 scan range]` = `400m/z-1400m/z` (rule acquisition; conflicts recorded in
    `PXD054404.evidence.json`). `comment[chromatography duration]` remains `not available`.
  - Instrument: Orbitrap Fusion (`MS:1002416`); DDA (`PRIDE:0000627`); HCD represented as
    `NT=beam-type collision-induced dissociation;AC=MS:1000422` (MS ontology; check requires MS).
- **Modifications / tolerances / mqpar**: no MaxQuant parameter file deposited. SDRF carries
  Carbamidomethyl (C, fixed), Oxidation (M, var), Acetyl (Protein N-term, var), Phospho (S,T,Y, var),
  TMT6plex (K fixed + Any N-term fixed; UNIMOD:737 for TMT11plex). PRIDE dataProcessingProtocol
  lists only Carbamidomethyl fixed + Oxidation variable; papers list the four mods; proteinGroups
  has Oxidation (M) and Phospho (STY) site columns but no N-term acetylation site columns.
  Source-order (paper > PRIDE protocol) applied, conflicts recorded, but **unconfirmed without
  mqpar**. `comment[precursor mass tolerance]` and `comment[fragment mass tolerance]` = `not available`
  (no tolerance reported anywhere); convert-openms stops on `not available`, as documented.
- **Generic TMT label deposit**: legacy PRIDE design file has generic `comment[label]=TMT`; SDRF
  uses the 11 explicit TMT11plex channel labels as exhaustive structural placeholders (no sample
  identity implied).

## Author data needed to unblock

1. MaxQuant experimental design / `mqpar.xml` mapping experiment (1–5), fraction (1–9), reporter
   channel (1–11 = TMT126…TMT131C) to sample ID; best also includes experiment names/study.
2. Authors' sample/channel sheet mapping each plex/channel to sample ID, sex, treatment
   (filtered air / ECS / LPS), exposure duration/recovery (3-week, 10-week, 10-week+4-week
   recovery), replicate/pool, and study (2024 ETS vs 2025 LPS).
3. Deposited MaxQuant parameter file (`mqpar.xml`, `summary.txt`, or `parameters.txt`) to settle
   fixed/variable modifications and precursor/fragment tolerances.
4. Clarification whether G1 belongs to the 2025 LPS study or to PXD054404 ETS scope.

## Deterministic status of this preservation draft

- Built only by `sdrf-tools build` from `samples.tsv` + `technical.tsv`; digest
  `cae83bc7a39a68081b52cc5166b5eefb81d3f86273a3fe48e47ebbf717cc6df1`.
- Provenance: single initial `annotate` entry by `sdrf-annotate` / producer / model
  `deepseek-v4.1-flash` with QC block; no review entry, no PASS claim.
- `structure` exit 0; `reconcile` exit 0; `rules` exit 0; `check` CLEAN exit 0; `score` 83/100
  (design 0/100 expected: no factor values / no biological or technical replicate columns due
  unmapped design); `parse_sdrf validate-sdrf --use_ols_cache_only` exit 0 with warnings
  (missing recommended replicates; A/J not in NCBITaxon; PRIDE parent unverified offline; live OLS
  timed out at 180 s); `schema-check`, `manifest-coverage`, `manifest-scope`, `digest`,
  `qc --json`, `provenance check --require-reasons` all exit 0 (see `PXD054404.validation.txt`).
- Expected advisories: QC `ontology.valid` 0.5217 because `sdrf-tools build` emits bare TMT channel
  labels while QC's structural check expects `NT=/AC=` for `comment[label]`; missing
  biological/technical replicate columns and no factor column; `not available` tolerances block
  OpenMS conversion; placeholder `UNMAPPED_*` source names are not biological identities.
