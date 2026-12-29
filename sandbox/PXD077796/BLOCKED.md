# PXD077796 — BLOCKED (draft preserved for sandbox)

**Status:** BLOCKED — best-effort placeholder DRAFT SDRF, NOT for `datasets/`, NOT reviewed, NOT approved.

## Blocker

The study is a multiplexed **iTRAQ 8-plex** experiment with **two 8-plex experiments (plexes) × 11 IEF fractions = 22 `.wiff` raw files**, but **no deposited or published iTRAQ channel-to-sample map exists**. It is impossible to assign a biological sample or condition to any iTRAQ reporter channel without fabrication.

Exhausted channel-map sources (also recorded in `PXD077796.channel-map-audit.tsv`, `PXD077796.report.md` and `PXD077796.evidence.json`):

1. **Paper** (PMC13808469 / DOI 10.3390/toxics14111027): Methods state two independent 8-plex iTRAQ experiments, pooled internal standard in each plex, 3 biological replicates per condition, 11 IEF fractions; no channel table, no reagent numbers, no sample-to-channel assignment.
2. **Publication supplement** (`evidence/toxics-4625561-supplementary.xlsx`, all 7 sheets opened): only per-protein abundance/annotation result sheets; final analysis uses only 6 sample columns (`CD71`, `CD72`, `CD73`, `TD72`, `TD73`, `TD71`). No channel/plex labels, no design sheet.
3. **PRIDE deposit** (`evidence/files.json`, 69 files: 22 `.wiff`, 22 `.wiff.scan`, 22 `.mgf`, 3 `.xlsx`; PRIDE project record and files/all):
   - `AT_itRAQ1_BaseRuditapes_20141020_F001825_dat_rf_reportbuilder.xlsx`: Mascot search summary + protein families only.
   - `ATiTraq2_Ruditapes_F001868_dat_rf_reportbuilder.xlsx`: Mascot search summary + protein families only.
   - `CombinacioniTRAQS_Ruditapes.xlsx`: 14 sample-named abundance columns (`CD01, CD02, CD11, CD12, CD13, CD71, CD72, CD73, TD11, TD12, TD72, TD73, TD71, TD13`) with no channel numbers, plex labels, pooled-standard labels, or metadata explaining the extra 8 columns.
   - Raw `.wiff` headers (inspected on `AT_141021_i1con.1.wiff` and `AT_141028_i2conc.1.wiff`): file name as sample name, Analyst TF 1.6, TripleTOF 5600, method `iTRAQ AS MG TOP50 90min.dam`; no channel or sample identities embedded.
   - PRIDE project record has only organism/organism part (Ruditapes philippinarum, digestive gland); `/samples` endpoint returns 404.
4. **Europe PMC supplementary / BioStudies / PMC OA S3:** same supplement workbook + 3 figure images only; BioStudies `S-EPMC13808469` returned `Study not found`; PMC OA has only PDF/XML/text/metadata and figures.
5. **Linked repositories:** Data Availability cites only PRIDE PXD077796; no GitHub/Zenodo/figshare/OSF/Dryad/Mendeley deposit. RuphiBase is a sequence database, not a study design repository.
6. **Cross-validation:** no candidate map exists to reconstruct/verify; raw filename prefixes (`i1con`, `i2conc`) only indicate two 11-fraction acquisitions, not sample or channel identity.

`sdrf-tools channel-evidence PXD077796` was run twice; both attempts timed out on `www.ebi.ac.uk` (60 s read timeout, exit 2). The five rungs were then checked manually from the downloaded record.

## Conflicting/inconsistent evidence

- **14 vs 6 samples:** `CombinacioniTRAQS_Ruditapes.xlsx` has 14 sample columns (8 `CD*`, 6 `TD*`); publication abstract/Methods/report and final supplement use 3 biological replicates per condition = 6 samples (`CD71-73`, `TD71-73`). The extra 8 columns' identity, condition, plex and role (pilot? time-course? pooled standards?) are unrecorded.
- **FDR:** Paper Methods 2.5 says FDR <0.05%; PRIDE `dataProcessingProtocol` says FDR <1%. Not an SDRF column.
- **Protein count:** Paper states 2508 identified proteins; supplement `All detected proteins` has 2509 data rows. Not an SDRF column.
- **PTM conflict:** PRIDE structured `identifiedPTMStrings` says `"No PTMs are included in the dataset"`, but both deposited Mascot reportbuilder exports specify fixed `Methylthio (C)`, `iTRAQ8plex (N-term)`, `iTRAQ8plex (K)` and variable `Deamidated (NQ)`, `Oxidation (M)`, `iTRAQ8plex (Y)`. The SDRF uses the deposited Mascot search settings (search-settings precedence) and the manifest records the conflict on all 6 modification claims under `rule: search`.
- **Raw-file/plex mapping:** 22 raw files are 11 fractions × 2 filename prefixes; which sample set belongs to `i1con` vs `i2conc` and which channels are the two pooled internal standards is unknown.

## Draft artifacts (sandbox preservation only)

- `PXD077796.sdrf.tsv` — built with `sdrf-tools build` from `PXD077796.samples.tsv` + `PXD077796.technical.tsv` + `evidence/files.json`; **176 rows × 33 columns**; templates `ms-proteomics@2.0.0`, `invertebrates@1.1.0`.
- **Placeholder convention:** 22 raw runs × 8 iTRAQ8plex channels = 176 rows. `source name` = `UNMAPPED_<full-raw-file-stem>_iTRAQ8_channel_N`, e.g. `UNMAPPED_AT_141021_i1con.1_iTRAQ8_channel_1`. `N=1..8` maps to fixed channel tokens `iTRAQ113`, `iTRAQ114`, `iTRAQ115`, `iTRAQ116`, `iTRAQ117`, `iTRAQ118`, `iTRAQ119`, `iTRAQ121`. These are **not** biological samples, replicates, or sample/channel assignments.
- **No fabricated factors/replicates:** no `factor value[...]` column (control vs AuNP condition cannot be assigned to channels), no `characteristics[biological replicate]`, no `comment[technical replicate]`. Mapping-dependent `characteristics[sample type]`, `[pooled sample]`, `[treatment]`, `[strain or breed]` are `not available`; `[disease]` is `not applicable` (ecotoxicology, no disease model); `[organism]` = `Ruditapes philippinarum`, `[organism part]` = `digestive gland`, `[developmental stage]` = `adult` (paper Methods 2.1).
- **Supported technical values:** TripleTOF 5600 (`MS:1000932`), DDA (`PRIDE:0000627`), trypsin (`MS:1001251`), IEF (`PRIDE:0000553`, 11 fractions from `.N.wiff` filenames), TCEP (`PRIDE:0000609`), MMTS (`PRIDE:0000605`), tolerances 100 ppm / 0.8 Da and modifications from both Mascot exports (`UNIMOD:39`, `UNIMOD:730`, `UNIMOD:7`, `UNIMOD:35`).
- `PXD077796.evidence.json` — schema-valid manifest with 37 claims, scopes (`all_rows` expected 176; per-fraction runs selectors), 6 resolved conflicts (PTM field), 6 uncertainties, 4 unavailable sources, limitations.
- `PXD077796.validation.txt` — exact deterministic commands, outputs and exits.
- `PXD077796.provenance.json` — single initial `annotate` entry (`sdrf-tools provenance append`, actor agent `sdrf-annotate` producer, model `deepseek-v4.1-flash`) with attached QC; no review entry, no PASS.
- Supporting: `PXD077796.build_tables.py`, `PXD077796.samples.tsv`, `PXD077796.technical.tsv`, `PXD077796.build_evidence.py`, `PXD077796.channel-map-audit.tsv`, `PXD077796.report.md`, `evidence/`.

## What would unblock

The authors'/depositors' iTRAQ experimental design sheet giving, for each of the two 8-plex plexes:

1. iTRAQ reagent/channel (113, 114, 115, 116, 117, 118, 119, 121) → sample ID map, including which channel is the pooled internal standard;
2. which samples/sample IDs (`CD01`, `CD02`, `CD11-13`, `CD71-73`, `TD11-13`, `TD71-73`) belong to each plex and their biological condition/replicate identity;
3. confirmation of which 3 control and 3 treated samples correspond to the publication's reported replicates, and what the other 8 columns in `CombinacioniTRAQS_Ruditapes.xlsx` are;
4. preferably the ProteinPilot/Mascot sample layout or channel assignment export.

Then rebuild from tables with real `source name`/`characteristics[...]`/`factor value[...]` and rerun full validation and independent review.

## Draft validation summary

- Artifact digest: `b8778179595bd74ff880b48ce6b2382ed4a6b588e877c74060043d47390ba17c`
- parse_sdrf validate-sdrf: live OLS timed out (300 s, exit 124); `--use_ols_cache_only` exit 0 (warnings only: omitted recommended replicate columns; PRIDE:0000627 parent lookup skipped offline).
- structure exit 0; check live OLS timed out (90 s, exit 124), `check --offline` exit 0 CLEAN; score exit 0 (80/100; design 0 expected: no factor/replicates); reconcile exit 0; rules exit 0.
- schema-check exit 0; manifest-coverage exit 0 (15 columns); manifest-scope exit 0 (3168 claimed, 0 conflict/mismatch/unclaimed, 1056 sentinel); digest exit 0; qc --json exit 0 (structural ontology advisory on bare iTRAQ label tokens documented in validation.txt).
- provenance check `--evidence --require-reasons` exit 0; single annotate entry with QC; no review entry/PASS.
