# PXD086882 — BLOCKED (best-effort DRAFT for sandbox preservation)

**Do not promote to `datasets/`.** This is a blocked draft preserved for `sandbox/PXD086882/`. No independent review or approval has been run; there is no PASS claim. The SDRF uses explicit unmapped channel placeholders and is NOT a resolved sample/channel annotation.

## Blockers

1. **Missing per-run TMTpro 16plex channel-to-sample map.**
   - PRIDE PXD086882 `sampleProcessingProtocol` states: *"The channel content of each run is not available in this data set."*
   - The dataset is a replicate of MassIVE MSV000088167: 91 vendor `.raw` runs (Prep1 43 + Prep2 48), TMTpro 16plex SCoPE2 single-cell/nPOP benchmark of HeLa and U-937 cells.
   - Preprint v2 (`10.1101/2021.04.24.441211`, 2021-09-28) confirms TMTpro 16plex with 12 single-cell labels per SCoPE2 cluster plus an isobaric carrier and a bulk reference, but gives **no channel labels** for carrier/reference and **no per-run assignment** of HeLa cells, U-937 cells, negative controls, carrier, reference, or unused channels.
   - `sdrf-tools build` refuses an incomplete channel map; inventing assignments is forbidden. This draft therefore represents every deposited raw run with 16 **unmapped placeholder** rows.
2. **Linkage of processed single-cell IDs is absent.**
   - The linked Leduc et al. 2021 data page (`https://scp.slavovlab.net/Leduc_et_al_2021`) provides `Cells.csv` with only 163 processed cell columns (`id` i10–i256; `celltype` H/U = 95 H / 68 U) and no raw file, TMT channel, SCoPE2 set, or run mapping.
   - `Peptides-raw.csv`, `Proteins-processed.csv`, `HeLa-proteins.csv`, `U-937-proteins.csv` headers contain only those cell IDs; `CellCycle-Proteins.csv` has only protein/phase.
3. **Deposited experimental-design SDRF not opened.**
   - PRIDE `other_files` contains `MSV000088167.sdrf.tsv` (96,321 bytes; PRIDE fileCategory `EXPERIMENTAL DESIGN`).
   - Per sdrf-annotate Step 1 ("a deposited SDRF is never consulted") and `channel-evidence.py` (which explicitly excludes `*.sdrf.tsv`), it was **not opened** and is not cited as evidence. It may hold a design table, but under this workflow it cannot be used.
4. **Deposited search outputs do not contain a channel map.**
   - `Prep1/2_summary.txt` list raw stems only; `Prep1/2_parameters.txt` list search settings only; `Prep1_tables.pdf` documents MaxQuant columns.
   - `evidence.txt`, `peptides.txt`, `proteinGroups.txt`, `msms.txt`, `allPeptides.txt` headers have no `Experiment`/sample-name column and only generic `Reporter intensity corrected 1..16` / `Reporter intensity 1..16` columns.
   - Bounded raw header read `eAL528_2.raw` and mzML header show Q Exactive and method path, no channel map.
5. **Journal article applicability.**
   - PRIDE reference DOI `10.1186/s13059-022-02817-5` (Genome Biology 2022, PMC9756690) describes the **separate companion** MassIVE MSV000089159 / PXD086824 pSCoPE/plexDIA melanoma/U-937 study and does not cite MSV000088167/PXD086882. Its supplement is not a source for this dataset; Europe PMC supplementaryFiles returned HTTP 502.
   - The protocol cited by PRIDE is bioRxiv v2, which has no supplementary files.
6. **Other unavailable/limited sources:** `scope2.slavovlab.net/nPOP` 404; `github.com/Andrew-Leduc/CellenONE_mapper` 404; GitHub `SlavovLab/nPOP` contains only analysis code for the journal article (expects a local `annotation.csv` for the separate pSCoPE dataset); `sdrf-tools channel-evidence` timed out on its PRIDE lookup (exit 2); live OLS in `parse_sdrf validate-sdrf` timed out (exit 124; cache-only fallback used).

## Conflicts and uncertainties recorded

- **Resolved instrument conflict (`acquisition`):** raw header/mzML and PRIDE say **Q Exactive** (`MS:1001911`); preprint says Q-Exactive; MassIVE PROXI says `QE Basic`. Chosen `NT=Q Exactive;AC=MS:1001911` (raw-header precedence); MassIVE value rejected.
- **Unresolved modification-position conflict (`search`):** preprint Methods and `parameters.txt` say protein N-terminal acetylation / `Acetyl (Protein N-term)`; `summary.txt` says `Acetyl (N-term)`, which `sdrf-tools search-params` maps to `PP=Any N-term`. Written as `NT=Acetyl;AC=UNIMOD:1;PP=Protein N-term;MT=Variable` per protein-N-term acetyl guidance and flagged under `uncertainties`.
- **Precursor tolerance:** not stated in `parameters.txt` (MS/MS tolerances only: FTMS 20 ppm, ITMS 0.5 Da, TOF 40 ppm); `ccms_parameters/params.xml` was not included in PRIDE. Written `not available`; causes `parse_sdrf convert-openms` failure as expected.
- **MaxQuant version wording:** deposited `parameters.txt` is 1.6.7.0; preprint text says searches used 1.6.0.16/1.6.2.3. Deposited search output takes precedence.
- **Preprint internal sample-prep details:** Results says 75 ng/µl trypsin, 5 h, 13.5 nl total; Methods says 100 ng/µl, 1 mM HEPES, 14 nl total, 5 h. No SDRF column carries reagent concentration.
- **Unknown per-row fields:** `characteristics[sample type]`, `[organism part]`, `[cell type]`, `[disease]`, `[age]`, `[sex]`, `[cells per well]` are `not available`; `characteristics[cell identifier]` is `not applicable`; `comment[carrier channel]`, `comment[reference channel]`, `comment[chromatography duration]` are `not available`. No factor value column was created and no biological/technical replicate placeholders were invented.
- Cellosaurus lookup validated HeLa (`CVCL_0030`, uterine cervix `UBERON:0000002`, HPV-related cervical adenocarcinoma, 30Y6M, female) and U-937 (`CVCL_0007`, hemolymphoid system `UBERON:0002193`, adult acute monocytic leukemia, 37Y, male) metadata, but the cell-line assignment per channel is unknown. `cell-lines@1.1.0` was **not** declared because its required `characteristics[cell line]` column forbids reserved words.

## Placeholder conventions (not asserted channel identities)

- **Row grid:** 91 raw runs × 16 TMTpro channel-order placeholders = **1456 rows**.
- **`source name`:** `UNMAPPED_<raw stem>_TMTpro_channel_01` … `_16` (e.g. `UNMAPPED_eAL528_2_TMTpro_channel_01`). These explicitly encode that the channel-to-sample mapping is unknown; they are not biological sample names.
- **`assay name`:** raw file stem (e.g. `eAL528_2`), shared by the 16 placeholder channels of one run.
- **`comment[data file]`:** deposited vendor `.raw` filename exactly; the 91 `.mzML` files are MassIVE-converted peak lists and are excluded.
- **`comment[label]`:** the 16 standard TMTpro-16plex channel-order tokens in kit order as **unmapped row placeholders**:
  `TMT126, TMT127N, TMT127C, TMT128N, TMT128C, TMT129N, TMT129C, TMT130N, TMT130C, TMT131N, TMT131C, TMT132N, TMT132C, TMT133N, TMT133C, TMT134N`.
  These are PRIDE ontology terms and satisfy build/validation, but they do **not** assert which channel is carrier, reference, unused, negative control, HeLa or U-937, nor a verified mapping to MaxQuant reporter indices 1..16.
- **`characteristics[single cell isolation protocol]`:** `cellenONE` is populated at study level because the single-cell template requires an actual controlled value (`not available` is an error). Placeholder rows may include carrier/reference/control channels that were not isolated by cellenONE; documented as a placeholder-level simplification.
- **`characteristics[organism]`:** `Homo sapiens` (all material human).
- **`comment[fraction identifier]`:** `1` (one raw file per SCoPE2 set, no fractionation reported).
- **`comment[sample preparation batch]`:** `Prep1` for 43 runs, `Prep2` for 48 runs from the deposited MaxQuant folders.
- **Technical values:** Q Exactive `MS:1001911`; DDA `PRIDE:0000627`; trypsin `MS:1001251`; HCD/beam-type CID `MS:1000422`; collision energy `33 NCE`; fragment tolerance `20 ppm`; MS2 analyzer orbitrap `MS:1000484`; modifications TMTpro `UNIMOD:2016` fixed on K and Any N-term, Oxidation `UNIMOD:35` M variable, Acetyl `UNIMOD:1` Protein N-term variable; precursor tolerance/chromatography duration/carrier/reference channel `not available`.
- **Templates:** `ms-proteomics@2.0.0`, `human@1.1.0`, `single-cell@1.0.0`. No `cell-lines`; no DIA/clinical/oncology.

## Equivalent non-SDRF author information needed to unblock

A non-SDRF deposition or author-provided table mapping **each raw file × each of the 16 TMTpro channels** to:
- sample role/type: HeLa single cell, U-937 single cell, negative control, carrier, reference, or unused;
- single-cell identifier (e.g. matching `Cells.csv` IDs where applicable) and cell line / Cellosaurus accession for single-cell rows;
- carrier channel token and reference channel token (not just "carrier" and "reference");
- optionally acquisition date/batch and precursor tolerance / `ccms_parameters/params.xml`.

Alternatively, explicit maintainer authorization to treat the deposited `MSV000088167.sdrf.tsv` as an author experimental-design source (contradicts current sdrf-annotate Step 1) plus independent validation.

## Draft artifacts and deterministic results

- `PXD086882.sdrf.tsv` — built by `sdrf-tools build` from `samples.tsv`, `technical.tsv`, `runs.tsv`; **1456 rows × 37 columns**; digest `51ff5892bba171f03c2973c98d37a199e1fa0358e580855a497abc055347b575`.
- `PXD086882.evidence.json` — schema-check valid (exit 0); manifest-coverage exit 0; manifest-scope exit 0 on the matching digest.
- `PXD086882.provenance.json` — single `annotate` entry by agent `sdrf-annotate`, producer, model `deepseek-v4.1-flash`, with `qc`; `provenance check --evidence --require-reasons` exit 0. No review entry.
- `PXD086882.validation.txt` — full commands/outputs/exits.
- Checks: `structure` exit 0; `check` CLEAN exit 0; `reconcile` exit 0; `parse_sdrf validate-sdrf --use_ols_cache_only` exit 0 (warnings: missing recommended biological/technical replicate; PRIDE parent unverified without live OLS); `score` 82/100 (Design 0, no factor); `rules` exit 1 expected organism-part BLOCKER (`not available` organism part for unmapped channels); `parse_sdrf convert-openms` exit 1 expected (precursor mass tolerance `not available`). Live OLS parse_sdrf timed out (exit 124). No review was requested/performed.
