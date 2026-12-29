# BLOCKED: PXD075340 — sandbox draft (not for datasets/ submission)

Status: **BLOCKED sandbox draft** (independent review FAILED the initial draft; the acquisition blocker requires spec/ontology/curator resolution).

## Blocking issue

The required SDRF column `comment[proteomics data acquisition method]` has **no truthful PRIDE:0000659 descendant** for 49 of the 50 deposited runs:

- All 48 `D_*.raw` HDX runs plus `UN_NPR1_only_MSMS_050.raw` (49 files) were acquired with the Thermo method `HDX_standard_TMstnds_CV_Oct24.meth`: **two MS1 scan experiments per cycle (120K 350–2000 and 15K 150–400), zero MS2 scan events**, verified from bounded reads of every raw header (`evidence/raw_headers_summary.tsv`).
- Only `8MUrea_pep2_018.raw` is DDA (`HDX_FastMSMS_DualColumn_CV_Oct24.meth`: MS1 60K + MS2 with HCD 30% NCE and CID 35% NCE on an ion trap; Byonic peptide outputs for both NPR1 and MED15A cite its scans).
- OLS4 descendants of `PRIDE:0000659` (Proteomics data acquisition method) currently expose only: SWATH MS (`PRIDE:0000447`), Data-independent acquisition (`PRIDE:0000450`), MSE (`PRIDE:0000451`), HDMSE (`PRIDE:0000452`), PAcIFIC (`PRIDE:0000453`), All-ion fragmentation (`PRIDE:0000454`), SONAR (`PRIDE:0000462`), PRM (`PRIDE:0000463`), Data-dependent acquisition (`PRIDE:0000627`), Parallel reaction monitoring (`PRIDE:0000629`), Selected reaction monitoring (`PRIDE:0000630`), diaPASEF (`PRIDE:0000650`). There is **no MS1-only or HDX acquisition term**.
- The `ms-proteomics` 2.0.0 template makes `comment[proteomics data acquisition method]` **required**, with `allow_not_available=false` and `allow_not_applicable=false`. Writing DDA for the 49 MS1-only files is factually false (review finding 1:0, important) and was rejected.
- Current sandbox draft therefore writes **`not available` as a documented placeholder for rows 1–49** and true DDA for row 50. This deliberately violates the required controlled column so validation fails rather than mislabeling the runs.

## Independent review findings addressed

- **Finding 1:0 (important, acquisition, deferred):** rows 1–49 previously asserted DDA (`PRIDE:0000627`), contradicted by raw headers. Repaired to `not available` placeholder; finding marked `deferred` in provenance with BLOCKED rationale; needs spec/ontology term or curator guidance.
- **Finding 1:1 (minor, collision_energy, fixed):** row 50 `comment[collision energy]` now populated as `30% NCE;35% NCE` (raw header: HCD 30% NCE, CID 35% NCE; template permits semicolon-separated energies). `comment[dissociation method]` remains `not available` because it is single-valued and both CID and HCD are present.

## Other conflicts / limitations (full detail in `PXD075340.evidence.json` and `PXD075340.report.md`)

- **Longest HDX time point conflict (resolved, design):** paper Methods/Fig. 4 legend, MOESM3 Statistics (`3s, 1min, 20min, 2hr`) and PRIDE protocol say **2 h**, while 12 filenames use `3h` and HDExaminer `Summary_Table.csv` records `10800 s` (3 h). Written as `2 h`; structured conflict recorded on `characteristics[HDX labeling time]` and `factor value[HDX labeling time]`.
- **No deposited search configuration** (Byonic parameter export, mqpar.xml, fragger.params absent): `comment[modification parameters]`, `comment[precursor mass tolerance]` and 8MUrea `comment[fragment mass tolerance]` are `not available`; hit-level M oxidation/N deamidation were not promoted to search settings.
- **Biological replicates:** MOESM3 Statistics states quadruplicate biological replicates per condition; each condition/time-point has 4 files. Replicates numbered 1–4 by acquisition order (`DisplayRowNumber`); cross-time-point pairing is not deposited and is disclosed. `comment[technical replicate]` omitted (not fabricated).
- **8MUrea peptide-identification standard:** contains both NPR1 and MED15A-KIX peptides (Byonic CSVs cite `8murea_pep2_018` scans); condition/composition not stated; `sample type=standard`, `sample group/HDX time=not applicable`.
- **8MUrea dual activation:** HCD 30% NCE and CID 35% NCE; collision energy populated as `30% NCE;35% NCE`; dissociation method not available (single-valued).
- **Chromatography duration:** `not available` (observed max-min finite spectrum RT span not extracted; programmed 10-min gradient and 19-min method duration not substituted).
- **8MUrea reduction:** `not available`; alkylation `not applicable` (no alkylating reagent; Byonic fixed mods empty across Cys peptides).
- **Unavailable sources:** Europe PMC `supplementaryFiles` timed out (supplement retrieved from PMC OA S3); BioStudies S-E13736206 404; Reporting Summary PDF image-only/no extractable text; MOESM1 gel/blot images not read.
- **Optional columns omitted:** `characteristics[treatment]`, `characteristics[strain or breed]`, `characteristics[growth condition]`, `comment[technical replicate]`.

## What would unblock

1. Add a controlled descent term under `PRIDE:0000659` (or an equivalent PSI-MS/PRIDE term accepted by the template) for **MS1-only acquisition / HDX-MS acquisition method** (e.g. an “MS1 only (HDX)” or “Hydrogen-deuterium exchange MS1 acquisition” child) and publish it in OLS/PRIDE, **or**
2. Extend `ms-proteomics` (or a future `hdx-ms` template) to permit an explicit HDX/MS1-only acquisition value (or a permitted reserved/qualifier for non-MS2 HDX runs), **or**
3. Obtain curator guidance on an agreed truthful encoding for HDX-MS MS1-only runs.

Once such a term/value exists, rebuild `samples.tsv`/`technical.tsv` via `sdrf-tools build` (rows 1–49 only; row 50 remains DDA), update the manifest claims/conflicts, revalidate (`parse_sdrf validate-sdrf`, structure, checks), and obtain a fresh independent review before any `datasets/` submission.

## Validation status of this sandbox draft

See `PXD075340.validation.txt` (REPAIR ROUND 1 / sandbox-draft section). Expected failures:
- `parse_sdrf validate-sdrf ... --use_ols_cache_only`: **exit 1** — ERROR: Column `comment[proteomics data acquisition method]` contains `not available` values but requires actual values.
- `sdrf-tools structure`: **exit 1** — `reserved-word-not-allowed [comment[proteomics data acquisition method]]: 'not available' is not an allowed value for this column`.
- `parse_sdrf convert-openms`: **exit 1** — precursor mass tolerance `not available` (no deposited search config).

Manifest checks still pass (`schema-check`, `manifest-coverage`, `manifest-scope` all exit 0); `check --offline` CLEAN; `score` 96/100; `rules` no finding; `reconcile` one expected minor PepsinA naming advisory.

SDRF digest (sandbox draft): `bd89fbd0593917bc4332a0eed8b256ac36631c30008a14a6c6a0fe9887cb6ed5`.
