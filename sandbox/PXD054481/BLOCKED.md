# PXD054481 — BLOCKED sandbox draft

**Status:** BLOCKED (best-effort placeholder draft preserved under `sandbox/PXD054481/`; not for `datasets/`, no review, no PASS).

**Artifacts**
- `PXD054481.sdrf.tsv` — 108 rows × 47 columns, built with `sdrf-tools build` from `support/samples.tsv` + `support/technical.tsv` + `evidence/files.json`
- `PXD054481.evidence.json` — schema-valid evidence manifest (`schema-check` exit 0; `manifest-coverage` exit 0; `manifest-scope` exit 0)
- `PXD054481.validation.txt` — deterministic checks and exits
- `PXD054481.provenance.json` — one initial `annotate` entry (actor `sdrf-annotate`, role producer, model `deepseek-v4.1-flash`, with QC); `provenance check --evidence --require-reasons` exits 0; `--require-review` still fails by design (no review)
- `PXD054481.report.md` — full report and evidence
- `support/` — tables, channel reconstruction check script/output, raw-header log, manifest generator, contract

**Digest (SHA-256 of SDRF content):** `ce498386e2516ba27304edf43fc35c685abd4680020e76f8e6624008f3adc9c2`
**Templates:** `ms-proteomics@v2.0.0`, `human@v1.1.0`, `cell-lines@v1.1.0`

## Blockers

1. **Missing TMT channel → sample map (primary blocker).**
   - Every one of the 6 deposited raw runs contains **18 active reporter intensity channels** in MaxQuant `proteinGroups.txt`/`evidence.txt` (all 18 channels populated in all 6 files).
   - The only sample-level public data, Data file S2 (`raw data` sheet), has **9 sample columns**: `Cal33_1..3`, `Cal33+DOX_1..3`, `Cal33+DOX+PROTAC_1..3`.
   - By reconstruction, those 9 columns match MaxQuant reporter columns **10–18** in order; columns **1–9** are independent active biological signals with no documented sample identity.
   - No source states the TMT plex/reagent or the MaxQuant column→TMT label mapping; no `mqpar.xml`, sample sheet, experimental design, or channel table is deposited. No source declares channels 1–9 unused.
   - The SDRF therefore represents all 6 runs × 18 channels as **placeholder channel rows**: source names `unmapped_channel_01` … `unmapped_channel_18`, labels `TMT126` … `TMT135N` (standard MaxQuant TMTpro-18 order; **unverified placeholders**), not fabricated biological sample identities.

2. **Unassignable per-channel experimental metadata.**
   - Because channels cannot be mapped to samples, `characteristics[treatment]`, `[condition]`, `[genotype]`, `[sample group]` are `not available` for every row. No `factor value[...]` column is declared (no fabricated factors; expected `no_factor_value` advisory).

## Conflicts and uncertainties recorded

- **PROTAC naming:** PRIDE `sampleProcessingProtocol` and Data file S2 `Cal33 analysis` sheet say **PROTAC97**; paper Methods and Data file S2 raw-data column headers say **PROTAC-21A** / PROTAC. Not equated in any source; treatment left `not available` and conflict recorded.
- **Fractionation:** paper/PRIDE say **8 fractions**; only **6 raw files** are deposited (`KK_fr123`, `KK_fr4`–`KK_fr8`), and MaxQuant `summary.txt` maps them to Fractions **1–6**. `KK_fr123` suggests pooling fractions 1–3, but no source states pooling; `comment[fraction identifier]` uses MaxQuant summary values 1–6 and the discrepancy is recorded.
- **Alkylation reagent:** paper/PRIDE say **chloroacetic acid (CAA)**; MaxQuant fixes **Carbamidomethyl (C)**; CAA abbreviation may mean chloroacetamide; conflict recorded as unresolved.
- **TMTpro modifications:** TMTpro (UNIMOD:2016) fixed on K and any N-term is **inferred** from TMT labeling and 18 active reporter channels; deposited `summary.txt` lists only Carbamidomethyl fixed and no `mqpar.xml` confirms the plex/label set.
- **Precursor mass tolerance:** absent from paper and `parameters.txt`; set `not available` (quantms/OpenMS conversion may stop on it).
- **Chromatography duration:** set `not available`; observed raw finite-spectrum RT span was not computed, and neither the programmed 120 min gradient nor the method filename was substituted.
- **Cell line metadata:** Cellosaurus **CAL-33 / CVCL_1108**, male, 69Y, tongue SCC, organism part `mouth`, sampling site `tongue`, ancestry `European ancestry` (from Cellosaurus `Caucasian`). The experiment used the CAL33 TR LZK WT derivative.

## What would unblock

An author-provided **per-(file × channel) sample key for all 18 channels** (or a re-deposited `mqpar.xml` / MaxQuant experimental design / sample table naming all 18 channels), including:
- which channel corresponds to which of the 9 documented samples (and identity/purpose of channels 1–9, or confirmation they were unused),
- the TMT reagent/plex and channel-label order,
- fraction pooling for `KK_fr123` vs `KK_fr4`–`KK_fr8`,
- confirmation of PROTAC-21A vs PROTAC97 and the alkylation reagent.
