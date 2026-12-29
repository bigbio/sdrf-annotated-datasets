# PXD054502 — BLOCKED sandbox draft

**Status: `BLOCKED`** — partial draft only; not independently reviewed and no review PASS is claimed.

## Blocker

The expII raw files (`TMS_129_*`) contain **four additional high-signal TMTpro reporter channels** (`TMT133C`, `TMT134N`, `TMT134C`, `TMT135N`; MaxQuant reporter channels 15–18) for which **no sample identity exists** in any source examined:

- Data S1 (`evidence/mmc2.xlsx`, sheets `DATASET II  CCCCP BORTEZOMIB)`, `DATASET III (SILENCING EEF1A1 )`, `DATASET IV (THRONCAT )`): 12 sample columns per dataset; no expII identities for these four channels.
- Paper (`evidence/article_fulltext.txt`, DOI `10.1016/j.celrep.2024.114803`), supplement (`evidence/mmc1.pdf`), PRIDE record/files (`evidence/pride.json`, `evidence/files.json`): no channel-to-sample key or `mqpar.xml`/`experimentalDesign.txt`.
- Europe PMC (`PMID 39361503`): no PMCID/full text or supplementary file beyond abstract.
- Public repositories cited in Data Availability/Code Availability: paper states code/additional information available from lead contact, no public repository found. No Zenodo/figshare/OSF/GitHub/GitLab sample sheet located.
- Deposit search: no MaxQuant `mqpar.xml`, `experimentalDesign.txt`, or sample sheet in the three `txt_exp*` zips or PRIDE file list.

Per the channel-map rule, the dataset remains blocked until these channels are assigned or explicitly declared unused.

## Sandbox draft placeholder representation

The sandbox SDRF (`PXD054502.sdrf.tsv`, **320 rows × 47 columns**) explicitly represents all 24 deposited raw files × active TMTpro channels:

- **expII:** 16 active channels × 8 files = 128 rows: 12 mapped Data S1 samples (96 rows) + **4 placeholder sources** (`PXD054502-expII-unmapped-TMT133C`, `PXD054502-expII-unmapped-TMT134N`, `PXD054502-expII-unmapped-TMT134C`, `PXD054502-expII-unmapped-TMT135N`; 8 rows each = 32 rows).
- **expIII:** 12 mapped channels × 8 files = 96 rows.
- **expIV:** 12 mapped channels × 8 files = 96 rows.
- **Total:** 320 rows (36 mapped source samples + 4 placeholder sources; one assay per 24 raw files).

Placeholder rows contain:
- source name `PXD054502-expII-unmapped-<label>`;
- observed `comment[label]` (confirmed by raw MS2 reporter-ion m/z + MaxQuant channel order; `evidence/channel_mapping.tsv`);
- `characteristics[sample group]`, `characteristics[treatment agent]`, `characteristics[siRNA]`, `factor value[sample group]`, `factor value[treatment agent]`, `factor value[siRNA]` = `not available`;
- `characteristics[biological replicate]` **left empty** (not fabricated); the template does not allow `not available` for this column, so `structure` passes but `parse_sdrf validate-sdrf --use_ols_cache_only` exits 1 with 32 expected `Empty value found` errors; documented in `PXD054502.validation.txt` and manifest limitations;
- experiment-level common cell-line metadata (HEK293T organism/cell line/tissue of origin) retained, but no channel/sample identity, treatment, group, siRNA or replicate is invented.

Placeholders are not study samples. Existing assignments for the 36 mapped sources are unchanged from the pre-sandbox draft (288 rows).

## Partial channel reconstruction limitations

- **expIV:** exact mapping between Data S1 columns and MaxQuant reporter channels (unique-gene residual std ~3e-7); raw MS2 reporter m/z confirms the 12-label set.
- **expII/expIII:** diagonal reconstruction from deposited MaxQuant peptide/protein reporter intensities to Data S1 values (unique-gene residual std ~0.08–0.12); order confirmed by raw reporter m/z and correlation. No deposited design file exists.
- **Cost of missing map:** 12 of 16 expII high-signal channels are mapped; the remaining 4 expII channels remain unknown placeholders.

## Recorded conflicts

- **Raw 18plex labels vs paper 16plex kit:** raw MS2 reporter m/z and MaxQuant channels require `TMT134C` and `TMT135N` (18plex-specific), while the paper key-resources table lists TMTpro 16plex Label Reagent Set `A44520`. Measured raw labels used; conflict recorded in `PXD054502.evidence.json` (`search` rule) and report/evidence.
- **Cleavage agent:** preparation/paper/PRIDE `Trypsin` (`MS:1001251`) vs MaxQuant summary `Trypsin/P` (`preparation` rule; search specificity recorded as conflict).
- **Organism part:** Cellosaurus/paper tissue of origin `kidney` (UBERON:0002113) vs PRIDE sample attribute `Hek-293t cell` (BTO:0002181) (`sample` rule).

## Other open limitations

- **Custom modifications `TST`/`BES`:** MaxQuant custom variable modifications AHA-biotin-PEG4-alkyne on M (mass 452.23833 Da) and beta-ethynylserine-azido-PEG3-biotin on T (mass 454.19989 Da) have no UniMod/PSI-MOD accession; encoded as user-defined `NT=...;MM=...;TA=...;MT=Variable` without `AC`; `sdrf-tools score` emits expected `Modification missing AC` warnings.
- **`comment[precursor mass tolerance]` = `not available`:** deposited summary/parameters give no precursor tolerance; `mqpar.xml` absent; software default not assumed; `parse_sdrf convert-openms` fails on this value (earlier round).
- **`characteristics[age]` and `characteristics[ancestry category]` = `not available`:** Cellosaurus CVCL_0063 age is Fetus (captured as developmental stage `late embryonic stage` UBERON:0007220), no numeric age/ancestry reported.
- **Recommended columns omitted:** `characteristics[cell type]`, `[individual]`, `[passage number]`, `[sample storage temperature]` not available in sources.
- **Live OLS validation timeout:** `parse_sdrf validate-sdrf` live OLS attempt exits 124; cache-only validation used.
- **expIV Ctrl** interpreted as DMSO vehicle control from CCCP-vs-DMSO design; its labelling window not stated.
- **expIV alkylation:** 40 mM iodoacetamide pre-alkylation plus later 10 mM TCEP/10 mM CAA; single-valued column records CAA only.

## What author data would unblock

To convert this blocked draft into a complete channel-mapped SDRF, provide:

1. **Complete channel-to-sample key for all 18 TMTpro channels** (or at least all 16 expII high-signal channels), explicitly assigning the four unassigned expII channels `TMT133C`, `TMT134N`, `TMT134C`, `TMT135N` (MaxQuant reporter channels 15–18) to samples/conditions/replicates, or written confirmation that they were intentionally unused/background.
2. **TMT kit/plex confirmation** for expII/III/IV: confirm whether 16plex A44520 or 18plex reagent was used (to resolve the `TMT134C`/`TMT135N` vs paper 16plex record conflict).
3. Ideally the deposited MaxQuant `mqpar.xml`/`experimentalDesign.txt`, modification definition file, and any sample/channel sheet from the lead contact.

Unblocking also permits:
- replacing placeholder rows with real mapped sample rows and filling `characteristics[biological replicate]` legitimately (which should clear the expected 32 `parse_sdrf` empty-value errors);
- resolving precursor mass tolerance and custom modification definitions if included in the author files.

## Validation status snapshot (details in `PXD054502.validation.txt`)

- `sdrf-tools build`: 320 rows × 47 columns, exit 0.
- `sdrf-tools structure`: exit 0 OK.
- `sdrf-tools check` (online/offline): exit 0 CLEAN.
- `sdrf-tools score`: exit 0, 94/100 (expected custom-mod AC warnings + missing recommended columns).
- `sdrf-tools reconcile`: exit 0.
- `sdrf-tools rules --offline`: exit 0.
- `parse_sdrf validate-sdrf --use_ols_cache_only`: **exit 1 expected** — 32 empty `characteristics[biological replicate]` errors on placeholder rows + offline `PRIDE:0000627` parent-term warning; live attempt exit 124 timeout.
- `sdrf-tools schema-check --schema evidence-manifest`: exit 0.
- `sdrf-tools manifest-coverage`: exit 0.
- `sdrf-tools manifest-scope`: exit 0.
- `sdrf-tools digest`: `e7d9f96302fb8761bec448dfc28ceb1ac36685b62ec9ae9259d0d82b3dcf6557`.
- `sdrf-tools qc --json`: exit 0, `validation=false` / `reanalysis.quantification=0.9` due the expected parse_sdrf placeholder empty-cell failure.
- `sdrf-tools provenance check --evidence --require-reasons`: exit 0 (2 entries: `annotate` + `revise`; diff check exit 0).
- No review entry, no approval or PASS claim.
