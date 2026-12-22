# IPX0017969000 (PXD081679) — scope notes

**Status:** ANNOTATED (REVIEW_PENDING; independent reviewer still required)
**Dataset:** Regulation on the metabolic synaptic pathway in the dorsal raphe nucleus in a rat model chronic olanzapine-induced body weight gain
**Rows × columns:** 480 × 35
**Templates:** ms-proteomics@1.1.0 + vertebrates@1.1.0 + clinical-metadata@1.0.0
**SDRF:** `datasets/IPX0017969000/IPX0017969000.sdrf.tsv`
**sha256 (LF-normalised):** `2c55f39fb5c79c32f5555bc6ac9463c6d23ddbcae38fde4096e8a35614421d4f`

## Stop gate (Step 0.5)
Neither `datasets/IPX0017969000` nor `datasets/PXD081679` existed on `origin/main`
(`git cat-file -e` exit 128 for both); `sdrf-tools curated` returned `[]` for both. No
prior annotation, so the dataset was annotated.

## What the deposit is
- 1 subproject (IPX0017969002), 40 Thermo `.raw` files = 2 TMTpro plexes (TMTpro-1,
  TMTpro-2) × 20 LC-MS fractions (f01–f20), plus `summary.compare.xlsx` (search output)
  and `IPX0017969002.xml`.
- Rat, dorsal raphe nucleus (DRN), chronic olanzapine (2.4 mg/(kg·d) in drinking water)
  vs 0.5% CMC-Na vehicle, 24 weeks, 12 animals per group (paper Table 2).

## Key decisions (evidence)
- **Instrument = Q Exactive HF-X (MS:1002877).** Raw header `Q Exactive HF-X - Orbitrap MS`
  / `Thermo Exactive`; XML `InstrumentList`; iProX subproject field. The deposit prose
  (record.json / paper Methods) names a Bruker **timsTOF Pro**, **diaPASEF** and **iTRAQ** —
  internally contradicted (the files are Thermo `.raw`, TMTpro, DDA/HCD), so the prose is a
  stale copy and was not used. `reconcile` records this as `MAJOR instrument_contradicted`;
  the raw header wins.
- **Acquisition = DDA (PRIDE:0000627), HCD (MS:1000422), 32 NCE.** Raw header ScanEvent 2
  `Deukalion.Tmt_MsMs.1`, `Fragmentation_HCD EnergyType="normalized" 32`, Top20
  (`Repeat_count 20`). MS1 350–1800 m/z, MS2 45k.
- **Label = TMTpro 16-plex (UNIMOD:2016).** File names `TMTpro-*`, method
  `TMT_60min_60k_45k.meth`, sample sheet column "TMT label".
- **Channel map** taken verbatim from `summary.compare.xlsx` sheet `ratio.info`; each
  channel is one sample row; 20 fractions per plex. Never reconstructed from run names.
- **Phenotype only where the deposit names it.** Paper Fig 2 legend names ADC = olanzapine and
  CHC = control, and those 240 rows carry `olanzapine-induced body weight gain` /
  `vehicle control` in `characteristics[phenotype]` and `factor value[phenotype]`. **HAC and
  HLC are left `not available`**: no deposited source names their condition. An assignment was
  computable (deposited comparison structure G01–G04, plus mean pairwise log2 correlation
  ADC-HAC 0.186, CHC-HLC 0.191, ADC-CHC 0.094) and it is scientifically plausible, but it is a
  cohort-level inference, not a deposited per-sample value, so it is not encoded. Their
  deposited codes stay verbatim in `source name`.
- **Organism = Rattus norvegicus (NCBITaxon:10116).** Paper "Sprague-Dawley"; iProX
  SpeciesList said `Rattus rattus` (10117), a dropdown artefact.
- **phenotype, not disease.** disease = `not applicable`; the olanzapine axis lives in
  `characteristics[phenotype]` / `factor value[phenotype]`.
- **Tolerances are `not available`.** The only 15 ppm figure in the deposit comes from a
  `dataProcessingProtocol` block that describes a DIA-NN 1.9.1 library-free timsTOF/diaPASEF/iTRAQ
  experiment — impossible for these Thermo TMTpro DDA `.raw` files — and no TMT search-parameter
  file exists (`summary.compare.xlsx` is protein-level ratios; the XML says `MS:1002864`). A value
  read from a block already falsified on instrument, acquisition and label is not evidence.
- **Modifications.** TMTpro K + peptide N-term Fixed asserted. Carbamidomethyl/Oxidation/
  Acetyl left `not available`: no deposited search-parameter file, XML ModificationList is
  `MS:1002864` "No PTMs", and the only prose that names them is the stale block above.

## Validation
- `parse_sdrf validate-sdrf -t ms-proteomics -t vertebrates -t clinical-metadata
  --use_ols_cache_only` → exit 0 (4 benign warnings: `study sample` is PRIDE:0001013 but
  missing from the OLS cache; the two phenotype values and `Sprague-Dawley` are free text).
- `sdrf-tools structure` → OK; `sdrf-tools check --offline` → CLEAN;
  `.github/scripts/sdrf_review.py` → OK, 1/1 clean.
- `sdrf-tools reconcile` → one `MAJOR instrument_contradicted` (the stale prose), resolved
  in favour of the raw header.
- Evidence manifest: `schema-check` valid; `manifest-coverage` exit 0 (24 columns covered).
- `review-gate track` → exit 0.

## Limitations (open items for the reviewer)
1. HAC/HLC → phenotype is **not** encoded: nothing in the deposit or paper names those codes'
   condition, so 240 rows are `not available` in `characteristics[phenotype]` and
   `factor value[phenotype]`. The factor remains non-hollow (ADC/CHC name 240 rows each); if the
   authors supply a statement naming HAC/HLC, the inferred levels can be restored.
2. Whether HAC vs ADC is a distinct experimental axis is undocumented; codes are pooled into
   one phenotype level where known, biological replicate numbered across them.
3. Search modifications are `not available` (stale prose + MS:1002864 + no search params).
4. Mix1/Mix2 (132C in each plex) are pooled references and were not annotated as samples.
5. No `parse_sdrf` version-pinned (`@1.1.0`) validation is possible with this build; the
   declared 1.1.0 contract was checked via `sdrf-tools structure`/`check` and the spec.
6. No independent review has run; this is a draft until a fresh reviewer approves it.
