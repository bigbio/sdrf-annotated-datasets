## PXD008985 — SCoPE-MS single-cell proteomics (BLOCKED)

**Blocker: TMT10plex channel → sample/condition map does not exist for the deposited mouse ES/EB differentiation arm (34 raw files) and is missing/conflicting for most human arms. No SDRF shipped.**

| | |
|---|---|
| Screen label | `include` (SCoPE-MS TMT10 single cells, human cancer lines + mouse ES/EB differentiation) |
| Publication | Budnik et al., Genome Biol 2018;19:161; PMID 30343672 / PMC6196420 / doi:10.1186/s13059-018-1547-5 (full text read; preprint doi:10.1101/102681 also read) |
| Deposited | 52 raw + 52 mzML + 8 search txt + 4 FASTA (PRIDE v3, 116 entries; MassIVE MSV000082077 118 rows). 3 exact duplicate raw pairs |
| SDRF would need | 34 mouse files × (8 single-cell channels + carrier 131 + empty 130N) plus human sets; per-cell day/condition identities are the unrecoverable part |

**Main blocker.** The paper quantifies single ES/EB cells at days 3, 5 and 8 after LIF withdrawal and states cells from different days were processed together, but nowhere assigns a differentiation day (or any sample identity) to a TMT channel or a raw file. `Fig_2_evidence.txt`/`Fig_2_msms.txt` have only `Raw file` and generic `Reporter intensity corrected 0..9` columns (no `Experiment` column). The only deposited MaxQuant `mqpar.xml` (from related old accession MSV000080489, not PXD008985) lists the 35 mouse raw files but has 35 blank `<experiments>` strings and no channel/sample names. Reporter intensity only identifies carrier 131 and low 130N, not day 3/5/8.

**Additional human blockers/conflicts.**
- `Set_3__170303LMRSAM00093_NC_set_50H_120min_50ms.raw` (Fig. 1b Set 3) is byte-identical (SHA-1 `4c952a74…`) to `Bulk/170303LMRSAM00093_NC_set_50H_120min_50ms.raw` and its evidence channel profile has only six high channels, not the published Fig. 1 Set 3 8-single-cell + carrier design; the actual Set 3 single-cell file appears missing/mislabeled.
- Fig. 1b Sets 1 and 2 and Fig. S2 Sets 1–3 have published channel maps (Fig. 1 Experimental Design Table; Fig. S2 table), but Fig. 1 carrier 131 is a 100 Jurkat + 100 U-937 mixture, not representable as one `characteristics[cell line]` under `cell-lines v1.1.0`; only 5/52 files have a nominal map.
- Fig. S3 `38D` technical-replicate files lack per-channel Jurkat/U-937 assignment; mCherry/iRFP files lack carrier identity/per-cell FACS channel map; Fig. S1c-d caption internally inconsistent ("6 channels ... other 4" vs four dilution channels + carrier 131); bulk/small_bulk six-channel runs lack per-channel sample/condition map; `rename_map.tsv` named in PRIDE description is absent (404); `160907A_NC_set#31A.raw` is cited by search results but absent from the deposit (exists only in related MSV000080489).

**Sources checked, all exhausted:**
| source | result |
|---|---|
| Paper + Additional file 1 PDF + PMC OA figures + bioRxiv preprint | design tables only for human Fig. 1b and Fig. S2; no mouse day key, no bulk/QC/S3/mCherry keys |
| PRIDE v3 `files/all`, record/protocols, PX XML; MassIVE MSV000082077 dataset_files/params/statistics | 116/118 entries; raw/mzML/search/fasta only; `params.xml` upload metadata only; `statistics.tsv` empty; no sample sheet |
| Related MSV000080489 (PXD005770) files, `search/mqpar.xml`, `evidence.txt`, updates | no channel map; experiments blank; older accession only |
| Europe PMC supplementary (PMC6196420) / PMC OA / publisher | only MOESM1 figure PDF; no extra tables; publisher HTTP 503 |
| supplemental website `slavovlab.net/2016_SCoPE-MS/`, `scp.slavovlab.net/Budnik_et_al_2017`, `nslavov/scp` markdown | links only back to MassIVE/PXD; no metadata |
| GitHub SlavovLab/nslavov repos; Zenodo/figshare searches; `scpdata` repo | no 2017 SCoPE-MS analysis repo or channel map; only poster/other projects |
| `sdrf-tools channel-evidence` / Web Archive / old blog | EBI timeout 60 s; Web Archive temporarily offline; Cloudflare 403 |

**Incidental discrepancies (recorded):**
- Per-file mzML/raw headers: 47 files LTQ Orbitrap Elite, 5 files Orbitrap Fusion Lumos (5 Lumos include two duplicate pairs; unique runs 46 Elite + 3 Lumos). PRIDE says 47/5; paper says Elite only; MassIVE PROXI says LTQ Orbitrap Elite + Orbitrap Fusion (not Lumos).
- Related mqpar says MaxQuant 1.5.5.1 vs paper/PRIDE 1.5.7.0; empty `<fixedModifications />` (no Carbamidomethyl); variable Oxidation, Acetyl (N-term), Deamidation, Phospho, Acetyl (K); enzyme Trypsin/P vs preparation Trypsin; no deposited human search params/tolerances.
- TMT10plex (UNIMOD:737), DDA TOP20 HCD; 130N empty; 131 carrier. Duplicate pairs: `170227...`=`small_bulk_170227...`, `170303LM...`=`Set_3__...`, `170303PM...`=`small_bulk_170303PM...`.

**Unblocked by:** authors' per-file × per-channel day/sample key for the mouse sets, clarification/replacement of Fig. 1b Set 3, per-channel bulk/S3/mCherry/S1 maps, deposited search parameter files, and a decision on duplicate raw files and mixed-cell-line carriers. Full report: `PXD008985.report.md`; per-file audit: `PXD008985.file_audit.tsv`.


---

## Sandbox preservation draft (2026-12-29)

**These are placeholder-only BLOCKED drafts for `sandbox/PXD008985/` preservation, NOT for `datasets/` and NOT reviewed/approved.**

No single canonical combined `PXD008985.sdrf.tsv` was created because human and mouse organism templates are mutually exclusive and the dataset mixes designs/instruments. All 52 deposited raw files are covered exactly once across five suffixed stems (10 TMT10plex channel-placeholder rows per raw file = 520 rows total):

| stem | deposited raw files | rows × cols | declared templates | instrument | digest (sha256) |
|---|---:|---:|---|---|---|
| `PXD008985.mouse_es_eb.sdrf.tsv` | 34 | 340 × 28 | ms-proteomics@v2.0.0, vertebrates@v1.1.0, single-cell@v1.0.0 | Orbitrap Elite (MS:1001910) | `101316596ccdc509e4b872cb5cf0498b2702a769e50e413f9d801c30e805b0a4` |
| `PXD008985.human_sc_elite.sdrf.tsv` | 10 | 100 × 29 | ms-proteomics@v2.0.0, human@v1.1.0, single-cell@v1.0.0 | Orbitrap Elite (MS:1001910) | `0607bc8dfe63ced895ac8e4f6b62deb7977c91ce32e4f80525d6f40a8fb4a52f` |
| `PXD008985.human_sc_lumos.sdrf.tsv` | 2 | 20 × 29 | ms-proteomics@v2.0.0, human@v1.1.0, single-cell@v1.0.0 | Orbitrap Fusion Lumos (MS:1002732) | `322a64201d9b6818c6e0e47d7eb0d34f4e5f0fb37cf2947b2d43b2da0da0af30` |
| `PXD008985.human_bulk_elite.sdrf.tsv` | 3 | 30 × 25 | ms-proteomics@v2.0.0, human@v1.1.0 | Orbitrap Elite (MS:1001910) | `86d38abdadd9199a7969130c8a4a8ed60cf04c89e05df542406a3e8843a87ee3` |
| `PXD008985.human_bulk_lumos.sdrf.tsv` | 3 | 30 × 25 | ms-proteomics@v2.0.0, human@v1.1.0 | Orbitrap Fusion Lumos (MS:1002732) | `5bf46ac6c86bded838f2a322f9c6343fa299e415916fae852ce9b2a4efe25fb6` |

Raw-file assignment: `mouse_es_eb` = all 34 `mouse_ESCs_EBs` files; `human_sc_*` = human Fig. 1b (Set 1/2/3 + 2 mCherry), Fig. S1 (2), Fig. S2 (3), Fig. S3 (2) files; `human_bulk_*` = the 3 `Bulk` and 3 `small_bulk` files (including the three byte-identical duplicate pairs, each deposited filename covered once). Instrument split follows per-file mzML headers, not PRIDE prose.

### Placeholder conventions (all stems)
- One row per (deposited raw file × TMT10plex channel): channels `TMT126`, `TMT127N`, `TMT127C`, `TMT128N`, `TMT128C`, `TMT129N`, `TMT129C`, `TMT130N`, `TMT130C`, `TMT131`.
- `source name` = `PXD008985_unmapped_<raw_stem>_<channel>`; `characteristics[cell identifier]` = `unmapped_<raw_stem>_<channel>` (single-cell stems only). These are explicit unmapped placeholders, not biological sample/cell identities.
- `assay name` = build default raw-file stem; `comment[data file]` = exact deposited raw filename; `comment[label]` = TMT10plex channel label (build emits bare channel label; QC ontology structural check flags NT=AC expectation — documented advisory).
- No `factor value[...]` columns: no channel-to-condition map exists; no factor invented.
- Sentinels only where template permits: `characteristics[sample type]`=`not available`; `characteristics[organism part]`=`not available`; `characteristics[disease]`=`not available`; human `characteristics[age]`/`[sex]`=`not available`; mouse `characteristics[developmental stage]`=`not available`; single-cell `characteristics[cells per well]`=`not available`; single-cell `characteristics[single cell isolation protocol]`=`not applicable` (template allows not applicable, not not available, used as placeholder with limitation); `comment[precursor mass tolerance]`/`comment[fragment mass tolerance]`=`not available`.
- Known technical values: organism per stem (`Homo sapiens` / `Mus musculus`); DDA `NT=Data-dependent acquisition;AC=PRIDE:0000627`; per-stem instrument from raw mzML headers; cleavage `NT=Trypsin;AC=MS:1001251` (preparation evidence; related old mqpar Trypsin/P search rule recorded separately); dissociation `NT=beam-type collision-induced dissociation;AC=MS:1000422` (HCD); TMT6plex fixed on K and Any N-term + Oxidation variable on M (UNIMOD:737/35; Paper/PRIDE; related mqpar conflict recorded in manifest). No Carbamidomethyl or other unverified mods asserted. `comment[fraction identifier]`=1 (single injection per file).
- Evidence manifests: each stem has `<stem>.evidence.json` with scoped claims, instrument conflict on Lumos stems, modification conflict vs related MSV000080489 mqpar, uncertainties/unavailable/limitations. Each stem has one initial `annotate` provenance entry (agent `sdrf-annotate`, producer, model `deepseek-v4.1-flash`) with QC attachment; no review entry, no approval.

### Expected check outcomes/advisories
- `parse_sdrf validate-sdrf` (declared templates, `--use_ols_cache_only` after live OLS timeout): exit 0 with warnings for missing recommended replicate columns and live ontology parent check skipped; no errors.
- `structure`: exit 0. `schema-check`, `manifest-coverage`, `manifest-scope`, `provenance check --evidence --require-reasons`: exit 0.
- `rules`: exit 1 expected — `characteristics[organism part] = not available` is not accepted by the curated corpus rule because placeholder rows have no mapped cell identity (manual curation needed); not fixable without inventing tissue/cell line.
- `reconcile`: exit 0; expected `instrument_contradicted` advisory on Elite stems only because PRIDE dataProcessingProtocol mentions Orbitrap Fusion Lumos globally while per-file mzML headers are Elite (Lumos stems agree).
- `score`: 79/100 (Good); Design 0 due no factor value and no biological replicate (expected; no channel map).
- QC ontology structural check flags bare `comment[label]` channel labels as needing `NT=;AC=` form because `sdrf-tools build` emits bare channel labels from `samples.tsv`; not hand-edited (build-only policy).

### What would unblock (unchanged)
Authors' per-(raw file × channel) day 3/5/8/sample/carrier/empty map for the 34 mouse files; replacement/clarification for Fig. 1b Set 3 raw (currently byte-identical to bulk `170303LM...`) and missing `160907A_NC_set#31A.raw`; per-channel maps for bulk/small-bulk, Fig. S3 38D, mCherry/iRFP carrier/FACS, Fig. S1a/c-d; deposited search parameter files for PXD008985 (mods/tolerances, MaxQuant version); decision on 3 byte-identical duplicate raw pairs and mixed Jurkat+U-937 carriers.
