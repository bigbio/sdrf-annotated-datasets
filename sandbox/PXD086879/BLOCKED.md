# BLOCKED — PXD086879

**Status:** BLOCKED — best-effort placeholder draft SDRFs preserved for `sandbox/PXD086879/`.
**Not for `datasets/`.** No review entry, no approval, no PASS claim.

## Why this dataset is blocked

PXD086879 is a PRIDE replicate of MassIVE MSV000089353 containing 49 Thermo Q Exactive `.raw`
files: 39 TMT SCoPE2 single-cell runs and 10 label-free human DIA runs. The deposit does not
contain permissible sample/channel maps for the TMT runs, and the DIA arm lacks the
run -> embryo/sister map. The deposited `MSV000089353.sdrf.tsv` (PRIDE `EXPERIMENTAL DESIGN`,
192,267 bytes) was **not opened or consulted** per the sdrf-annotate rule that a deposited SDRF
is never evidence.

### Blockers by raw file group

- **Mouse zygote/parthenote TMT, eAP006–009 (4 raw files):** no channel -> sample map.
  `MouseZygote.R` reads missing `annotation_parth_cutZygotes.csv`; the deposited
  `annotation_splitBlastomeres*`/`PlateNumber.csv`/`batch_splitBlastomeres.csv` cover only
  eAP105–eAP109, whose raw files are absent.
- **Mouse 4-cell mCherry TMT, wAP436–442 (7 raw files) + wAP320 (1 raw file):** no channel map /
  no processed table. `dartid.yaml` references absent
  `Experiment6_4cellstage_mCherry/{07_sc_mCherry,06_carrierRefcombined}/evidence.txt`;
  wAP320 is absent from DART configs and processed tables.
- **Human SCoPE2 TMT, wAP459/506/507 (3 raw files):** no channel -> sample map.
  `ev_updated.txt` contains reporter intensities only; `TwoCell_Human.R` reads absent
  `Exp8_humanUK_ProteinsXsamples.csv` and `Exp9_humanClinic_ProteinsXsamples.csv`.
- **Mouse 2-cell/4-cell SCoPE2 runs with Zenodo single-cell columns (24 raw files: wAP319,
  321–327, 401–411, 535–539):** Zenodo record 20279387 gives 128 single-cell columns
  (run + RI + cell/embryo label), but no full 16-channel layout for carrier/reference/control/
  empty/unused channels.
- **Human label-free DIA, wAP559–561, wAP591–597 (10 raw files):** no run -> embryo/sister map;
  `TwoCell_Human.R` reads absent `Exp_13_annotation.xlsx` and drops wAP561; all 10 runs contain
  1,140–1,809 genes (not blank controls), but embryo pairing/replicates cannot be assigned.

### Exact missing author files/keys needed to unblock

1. `annotation_parth_cutZygotes.csv` — per-run/channel design for eAP006–009.
2. `Experiment6_4cellstage_mCherry` processed table / channel layout — wAP436–442.
3. `Exp8_humanUK_ProteinsXsamples.csv` and `Exp9_humanClinic_ProteinsXsamples.csv` (or human
   SCoPE2 channel keys / `Exp8`/`Exp9` sample matrices) — wAP459/506/507.
4. `Exp_13_annotation.xlsx` — run -> embryo/sister and control map for the 10 DIA runs.
5. Full per-run 16-channel layout tables (carrier, reference, single cell, water control,
   unused/empty assignments) for the 24 mouse runs that have only Zenodo single-cell columns.
6. Author confirmation of TMT plex/reagent (TMTpro 16plex vs the Methods mention of TMT 18-plex)
   and search tolerances/modifications applicable to the deposited raw files (the deposited
   `mqpar.xml` / MaxQuant outputs belong to absent runs eAP103_re/eAP104–eAP109).

## Draft SDRF stems (all 49 raw files covered exactly once)

Built by `sdrf-tools build` from `evidence/draft_tables/<stem>/{samples,technical}.tsv`; never
hand-edited. Placeholders are explicit and no biological sample identity or factor is invented:
TMT runs have 16 channel rows per raw file with source names
`UNMAPPED_<run>_TMT<channel>`, `characteristics[cell identifier]` = `not applicable`, and
sample-specific TMT characteristics set to permitted `not available`/`not applicable`; DIA runs
have one row per raw file with source name/cell identifier `UNMAPPED_<run>`.

| stem | raw files | rows | columns | templates | digest |
|---|---:|---:|---:|---|---|
| `PXD086879-mouse-scope2.sdrf.tsv` | 36 mouse TMT runs | 576 | 34 | `ms-proteomics@v2.0.0`, `vertebrates@v1.1.0`, `single-cell@v1.0.0` | `e41d53246b2e16652e88aad878bad621e10706938e9493d0a6bb166c2382e0f6` |
| `PXD086879-human-scope2.sdrf.tsv` | 3 human TMT runs | 48 | 34 | `ms-proteomics@v2.0.0`, `human@v1.1.0`, `single-cell@v1.0.0` | `0cdf7f0853a7089b589e762d736f319df798f9d9e5301e283056450a8ed28ac4` |
| `PXD086879-human-dia.sdrf.tsv` | 10 human DIA runs | 10 | 35 | `ms-proteomics@v2.0.0`, `human@v1.1.0`, `single-cell@v1.0.0`, `dia-acquisition@v1.1.0` | `2dc63a0c15a906073ee903aa47ba0b137ec7643b5c1ced0d64159a59073d9ad7` |

Each stem has sibling `<stem>.evidence.json` (schema-valid with scoped claims, conflicts,
uncertainties, unavailable sources, limitations), `<stem>.validation.txt`, and
`<stem>.provenance.json` (one initial `annotate` entry via `sdrf-tools provenance append`, actor
agent `sdrf-annotate`, producer, model `deepseek-v4.1-flash`, with QC metrics from
`sdrf-tools qc --json`).

## Conflicts recorded in the manifests/report

- **Instrument (all stems):** 49/49 deposited raw headers and PRIDE `instruments` say `Q Exactive`;
  one Cell STAR Methods paragraph describes a `Thermo Eclipse Tribrid` acquisition (not the
  deposited raw files). Resolved to Q Exactive under rule `acquisition`.
- **TMT plex (TMT stems):** MaxQuant Methods paragraph and all deposited 16-channel
  DART/mqpar/annotation outputs use `TMTpro 16plex`; another Methods preparation paragraph mentions
  `TMT 18-plex reagents`. Resolved to 16plex placeholder channels under rule `search`, pending
  author confirmation.
- **Label method (DIA stem):** PRIDE project-level `quantificationMethods` lists both `Label free`
  and `TMT`; the 10 DIA runs are the label-free arm per PRIDE description, Cell paper and DIA-NN
  report (`13a_noLIB_.tsv`, no reporter channels). Resolved to `label free sample` under rule
  `search`; TMT belongs to the separate SCoPE2 stem.
- **mqpar belongs to absent runs:** deposited `mqpar.xml`/`parameters.txt`/`summary.txt` and
  `annotation_splitBlastomeres*` cover eAP103_re and eAP104–eAP109, whose raw files are not in the
  deposit; tolerances are therefore left `not available` rather than borrowing those values.
- **Counts:** paper reports 21 4-cell embryos vs 56 mapped 4-cell cells/17 embryo labels in the
  two deposited 4-cell CSVs (wAP436–442 table missing); paper reports eight human embryos for
  label-free DIA vs 10 deposited DIA runs (TwoCell_Human.R drops wAP561); Zenodo processed tables
  cover only 24 of 36 mouse TMT runs and 0 of 3 human TMT runs.

## Validation / check exits (summary)

| check | mouse-scope2 | human-scope2 | human-dia |
|---|---:|---:|---:|
| `parse_sdrf validate-sdrf --use_ols_cache_only` (live OLS timed out) | 0 (warnings) | 0 (warnings) | 0 (warnings) |
| `sdrf-tools structure` | 0 | 0 | 0 |
| `sdrf-tools check --offline` | 0 | 0 | 0 |
| `sdrf-tools score` | 0 (Design 0) | 0 (Design 0) | 0 (Design 0) |
| `sdrf-tools reconcile` | 0 (MAJOR instrument) | 0 (MAJOR instrument) | 1 (BLOCKER label-free vs project TMT + MAJOR instrument) |
| `sdrf-tools rules` | 1 (BLOCKER organism part not available) | 1 (BLOCKER organism part not available) | 1 (BLOCKER label-free due project TMT record/mqpar) |
| `schema-check` / `manifest-coverage` / `manifest-scope` | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 |
| `provenance check --evidence --require-reasons` | 0 | 0 | 0 |

`rules` blockers are expected consequences of the missing channel/sample maps (TMT organism part
cannot be assigned to unmapped channels; DIA label-free is contradicted only by the mixed
project-level record and mqpar from absent TMT runs). No review was dispatched or recorded and no
PASS is claimed. **Do not submit these drafts to `datasets/`; unblock with the author files above.**
