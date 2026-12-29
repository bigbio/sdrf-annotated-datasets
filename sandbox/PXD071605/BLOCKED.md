# BLOCKED — PXD071605

**Status: BLOCKED draft for sandbox preservation (NOT for `datasets/`, no review or approval, no PASS claim).**

## Blocking issue

The study is a TMT6plex experiment with six biological samples (three WT and three `rak1-1` biological replicates of 2-week-old *Physcomitrium patens* tissue) analysed across 30 deposited raw files (20 input fractions `fr01`–`fr20`, 5 acetyl-enriched pools `Acetyl_Pool1`–`5`, 5 phospho-enriched pools `phos_Pool1`–`5`). Each raw file is a pooled six-channel run. **No available source states which sample/replicate/genotype was labelled with which TMT6plex channel (TMT126–TMT131).** The channel-to-sample map is therefore missing.

The blocked draft is built from tables with `sdrf-tools build` as 180 rows × 39 columns and explicitly avoids inventing sample identities:

- `source name` = `UNMAPPED_<run>_<channel>` for each of the 30 raw files × 6 channels, where `<run>` is `fr01`–`fr20`, `Acetyl_Pool1`–`Acetyl_Pool5` or `phos_Pool1`–`phos_Pool5` and `<channel>` is one of the six nominal TMT6plex token placeholders `TMT126`, `TMT127`, `TMT128`, `TMT129`, `TMT130`, `TMT131`.
- Each `(file, channel)` row is a separate placeholder `source name`; these are **not** biological sample identities and do not assert that the same sample appears across runs/channels.
- `characteristics[genotype]` = `not available` on all rows. No `factor value[...]`, `comment[biological replicate]`/`characteristics[biological replicate]` or `comment[technical replicate]` values were fabricated; those columns are omitted.
- The specific TMT6plex channel names/order (`TMT126`–`TMT131`) are placeholder tokens from the TMT6plex channel vocabulary; the authors' actual channel order and sample assignment are unverified.

## Exhausted channel-map sources (ladder)

1. **Published paper and preprint**: published PDF (ORA, `https://ora.ox.ac.uk/objects/uuid:a69650ad-5d4e-4442-bac5-9abae17f9d5f/files/rkd17cw33t`) and bioRxiv preprint v1 PDF (`https://www.biorxiv.org/content/10.1101/2025.05.02.650421v1.full.pdf`). Both state three biological replicates per genotype, one sample per TMT6plex channel, equimolar mixing and fractionation, but give no channel numbers or channel-to-sample assignment.
2. **Supplementary files**: bioRxiv DC1 PDF and DC2 XLSX (all 20 sheets inspected; phylogenetic sequences, result/protein/PTM tables, GO tables, cross-study comparisons; no channel map). Published PDF's Supporting Information list (Figs S1–S9, Tables S1–S17) has no sample/channel table.
3. **PRIDE record and files**: 30 raw files + one `..._Ppatens_3xMulticonsensus.pdResultDetails` + `checksum.txt`; no sample sheet, search parameter export or design file. The 21-GB `.pdResultDetails` is a Proteome Discoverer 3.1.0.638 SQLite database whose schema contains only spectral/XIC detail tables (`MassSpectrumItems`, `XicTraceItems`, data-type/enum tables), no study/sample/channel table. `fr01.raw` header range read gives Orbitrap Eclipse, FAIMS CVs -40/-55/-70 and method `TMT6_3h_NCE-36.meth`, no channel/sample names.
4. **Europe PMC / other hosts**: PMID 42130229 has no PMCID/open full text; preprint `PPR1013373` fullTextXML returned HTTP 500 and supplementaryFiles returned an XML errorBean; bioRxiv DC3 absent (404); Wiley Supporting Information endpoints returned HTTP 403 Cloudflare challenge (recorded as unavailable; published PDF supporting list used as fallback).
5. **Data/code repositories**: Data availability cites only `PXD071605` and `PXD071573`; no Zenodo/figshare/OSF/Dryad/GitHub/GitLab. `PXD071573` is a separate timsTOF Pro 2 label-free RAK1::GFP IP-MS dataset (19 files including `.d.7z`, FASTA, SEARCH.zip, RESULT.zip), not a TMT channel map.
6. **Reconstruction/cross-validation**: no layout/sample sheet exists; no deterministic map can be reconstructed. `sdrf-tools channel-evidence PXD071605` gathered only PRIDE record + abstract and found no assignment quote. `sdrf-tools curated PXD071605` failed with exit 2 (`GitHub truncated the bigbio/sdrf-annotated-datasets listing`); main session verified absence from upstream datasets/sandbox and posted the claim in issue #8722 (comment id 8172399076).

## Conflicts, uncertainties and unavailable evidence

- **Resolved conflict**: organism label — PRIDE uses legacy synonym `Physcomitrella patens subsp. patens (moss)`; published paper uses current `Physcomitrium patens`. Same NCBI taxon 3218; chosen current label `Physcomitrium patens` (`rule: sample`, status resolved). Recorded in the evidence manifest.
- **TMT6plex modification ambiguity**: PRIDE/paper data-processing prose lists TMT modification at lysines and peptide N-termini as *variable*; no deposited Proteome Discoverer parameter/workflow export exists to confirm fixed vs variable roles or other PD search settings. Draft encodes `TMT6plex` (UNIMOD:737) as `MT=Variable` per prose and records this under `uncertainties`/`limitations`.
- **No deposited search parameter export**: modifications, ±10 ppm precursor/fragment tolerances, tryptic specificity without proline restriction and digestion enzyme come from PRIDE/paper prose only. `comment[cleavage agent details]` records preparation enzyme `Trypsin` (Trypsin Gold); "without proline restriction" is a search rule recorded in the manifest, not a second cleavage agent.
- **Organism part**: `plant` (BTO:0001481), supported by PRIDE structured organism part and paper's 2-week-old plants/tissue; paper imaging Methods also mentions `protonema tissue`, a finer term recorded under uncertainties.
- **Developmental stage**: `protonema whole plant development stage` (PO:0030006) inferred from 2-week-old protonema tissue; `parse_sdrf --use_ols_cache_only` warns this PO label is not in its EFO list, while `sdrf-tools check` and OLS verify PO:0030006.
- **Enrichment process**: `enrichment of phosphorylated protein` (EFO:0010806) for phos pools; input fractions `not applicable`; acetyl-lysine enrichment has no found EFO/PRIDE child term, so Acetyl_Pool rows are `not available` (recorded in limitations/uncertainties).
- **Fraction identifiers** follow deposited filename suffixes (`fr01`–`fr20` → 1–20; `Acetyl_Pool1`–`5` and `phos_Pool1`–`5` → 1–5); convention documented in manifest.
- **Optional omitted fields**: `comment[acquisition date]`, `comment[chromatography duration]`, `comment[number of MS1/MS2 spectra]`, `comment[fractionation method]` and demographics were not annotated (not extracted; no `not available` placeholders added). No full raw conversion/duration computation was done beyond bounded header reads.
- **Unavailable sources** (`unavailable` entries in manifest): Wiley Supporting Information (captcha, HTTP 403), Europe PMC preprint fullTextXML (server-error, HTTP 500), Europe PMC preprint supplementaryFiles (other, XML errorBean), `sdrf-tools curated` (other, truncated GitHub listing).

## Draft artifacts and deterministic checks

- `PXD071605.sdrf.tsv` — 180 rows × 39 columns; templates `ms-proteomics@2.0.0`, `plants@1.1.0`; digest `b74a97077b393c2a8244acc9f534cfd4c149d3fd42b4c2b2cd31795ddf95e626`.
- `PXD071605.evidence.json` — schema-valid manifest; 31 claims, 1 resolved conflict, 8 uncertainties, 4 unavailable sources, detailed limitations; all non-sentinel columns covered by claims.
- `PXD071605.provenance.json` — single initial `annotate` entry by agent `sdrf-annotate`, producer, `model=deepseek-v4.1-flash`, with `qc` block (`qc/1`); no review entry.
- `PXD071605.validation.txt` — full command/output/exit transcript.
- `samples.tsv`, `technical.tsv`, `runs.tsv`, `generate_tables.py`, `build_evidence_manifest.py` — source tables/scripts for rebuilding; `evidence/` retains record, publications, supplements.
- Check exits: `parse_sdrf validate-sdrf` live OLS attempt exit 124 (timeout), `--use_ols_cache_only` exit 0 (2 expected replicate warnings + PO/EFO cache note; ontology skipped warning); `structure` 0; `check` 0 (CLEAN); `score` 0 (81/100, expected Design 0/no factor); `reconcile` 0; `rules` 0; `schema-check` 0; `manifest-coverage` 0; `manifest-scope` 0; `digest` 0; `qc --json` 0; `convert-openms -t2` 0 (warnings); `provenance check --evidence --require-reasons` 0.
- Expected advisories: missing recommended replicate columns and no factor value (channel map unavailable); qc structural ontology flag for bare TMT6plex `comment[label]` tokens (bare channel tokens are the required build/spec form); PO:0030006 EFO-cache warning; `convert-openms` warnings for absent technical replicate and no factors.

## What would unblock

An explicit TMT6plex channel-to-sample table from the authors (or deposited Proteome Discoverer study/sample sheet / `.pdStudy` / `.pdResult` / search workflow export) mapping `TMT126`–`TMT131` to the six biological samples with genotype (WT vs `rak1-1`) and biological replicate. Ideally also deposit/confirm the PD search parameter export (fixed vs variable modification roles, especially TMT6plex). With that map, the six placeholder channels can be replaced by real source names/characteristics/factor values and the 180-row design can be submitted for review.
