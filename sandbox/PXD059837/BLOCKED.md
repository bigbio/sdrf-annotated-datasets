# PXD059837 — BLOCKED (sandbox draft)

**Status:** BLOCKED for `datasets/`; best-effort draft only for `sandbox/PXD059837/`.
**Reason:** The TMT10plex channel-to-sample map is missing. The deposit has 36 multiplexed `.raw` runs (12 TotalProtein SPS-MS3 fractions, 12 TiO2 phospho fractions, 12 FeNTA phospho fractions), each with ten TMT channels, but no source assigns any channel to the five WT or five Pim2-KO samples.

## What is in the draft

- `PXD059837.sdrf.tsv` — 360 data rows (36 runs × 10 canonical TMT10plex channels) × 37 columns; built with `sdrf-tools build` from `work/samples.tsv`, `work/technical.tsv`, `work/runs.tsv`; templates `ms-proteomics@2.0.0` + `vertebrates@1.1.0`.
- Placeholder source names: `PXD059837_unmapped_TMT126` … `PXD059837_unmapped_TMT131` (encode channel only; **not biological identities**).
- `characteristics[genotype]` = `not available` for all rows. No `factor value[...]` column is present: no per-channel genotype assignment exists, and `sdrf-tools structure` rejects a reserved-only factor column. This is the expected `no_factor_value` advisory.
- Canonical TMT10plex labels in `comment[label]`: TMT126, TMT127N, TMT127C, TMT128N, TMT128C, TMT129N, TMT129C, TMT130N, TMT130C, TMT131.
- Sample metadata: *Mus musculus*, spleen, CD8-positive alpha-beta T cell, cell, C57BL/6; disease / developmental stage / sex set `not available` where per-sample evidence is absent.
- Acquisition/prep/search: Orbitrap Fusion Lumos; DDA; TMT10plex; high-pH reversed-phase fractionation; Lys-C + trypsin preparation (two cleavage-agent columns) with MaxQuant search rule Trypsin/P recorded separately; DTT reduction, IAA alkylation; fixed TMT6plex (K and any N-term) + Carbamidomethyl (C); variable Oxidation (M), Acetyl (protein N-term), plus variable Phospho (S,T,Y) only on the 24 TiO2/FeNTA runs (sixth modification slot is `not applicable` on the 12 TotalProtein runs); fragment tolerance 20 ppm; precursor tolerance `not available` (not deposited); MS2 analyzer ion trap for TotalProtein, Orbitrap for phospho-enriched runs; chromatography duration `not available` (programmed gradient/method duration was not used).
- `work/` retains the generator script and source tables (`make_tables.py`, `samples.tsv`, `technical.tsv`, `runs.tsv`, `make_evidence.py`, `run_validation.sh`); `scratch/` is ignored.

## Conflicts and unresolved uncertainties

1. **Missing TMT10plex channel-to-sample map (blocker):** no source assigns TMT126…TMT131 to WT1–WT5 or KO1–KO5. Exhausted: paper (PMC12987625), three PMC supplements (including all 41 sheets of `jci-136-192928-s102.xlsx`), PRIDE record + 46-file list, all 10 deposited MaxQuant result/parameter files (headers of large tables included), representative raw headers, BioSample SAMN53298971 (RNA-seq only), and no cited code/data repository or external map. `sdrf-tools channel-evidence PXD059837` timed out (exit 2).
2. **TMT10plex vs method display name (resolved search conflict):** TotalProtein raw header method display name is `TMT11 Pierce QC Standard SPS-MS3`, while method path is `08222022_180_10xTMT_SPS_MS3.meth`, protocol says TMT10plex, and both MaxQuant searches export exactly 10 reporter channels. Chosen: TMT10plex; raw display name rejected (manifest conflict, rule `search`).
3. **WT/KO n discrepancy (unresolved):** Methods and Figure S6A state WT n=5 / Pim2-KO n=5 (matches 10 channels), while Figure S6 B-C legend says WT n=3 / KO n=3. Needs author clarification.
4. **Fraction identifiers in one SDRF:** unique nominal IDs 1–12 TotalProtein F1–F12, 13–24 TiO2 F1–F12, 25–36 FeNTA F1–F12 were assigned to avoid row-coordinate collisions across workflows; MaxQuant summary numbering differs (TotalProtein 1–12; phospho TiO2 1–12 / FeNTA 13–24). Documented as uncertainty.
5. **Search/prep differences:** preparation uses Lys-C then trypsin; MaxQuant summary search enzyme is Trypsin/P. Recorded distinctly.
6. **Precursor tolerance absent:** deposited parameter files lack main-search precursor tolerance; `not available` triggers `parse_sdrf convert-openms` failure (`Cannot read precursor mass tolerance: not available`).

## Evidence manifest, validation, provenance

- `PXD059837.evidence.json`: schema-valid; 34 claims (many scoped), 1 resolved conflict, 6 uncertainties, 3 unavailable sources, 14 limitations; `manifest-coverage` covers all 18 value columns; `manifest-scope` binding OK (0 mismatch/conflict, 7200 claimed, 360 inferred, 360 text-only identity/fraction rows, 2160 sentinel).
- `PXD059837.validation.txt`: full commands/outputs/exits. Key exits: structure 0, check 0 (CLEAN, 18/18 terms), score 0 (81/100; design penalty expected from missing factor), reconcile 0, rules 0, schema-check 0, coverage 0, scope 0, digest 0, qc 0, provenance append/check 0. `parse_sdrf validate-sdrf` live OLS timed out (timeout exit 124); cache-only run exit 0 with warnings (missing recommended replicate columns; cache ontology gaps for `study sample`, `PRIDE:0000627` parent, and strain text `C57BL/6`). `convert-openms` exit 1 on precursor tolerance. `audit-existing` exit 0 with expected major `no_factor_value` and minor placeholder source-name advisories.
- `PXD059837.provenance.json`: single initial `annotate` entry, actor agent `sdrf-annotate` producer, model `deepseek-v4.1-flash`, includes `qc` (`qc/1`), note records blocked sandbox draft; no review entry; `provenance check --evidence --require-reasons` exit 0. No review pass is claimed.

## What would unblock (needed author map)

Any authoritative channel-to-sample map, e.g.:
- authors' MaxQuant `mqpar.xml` / `experimentalDesignTemplate.txt` assigning TMT126–TMT131 to the 5 WT and 5 Pim2-KO samples;
- a supplementary sample/channel table; or
- PRIDE submitter clarification of channel order.

With that map: replace placeholder source names with real individual source names per channel, populate `characteristics[genotype]` and add `factor value[genotype]` (WT vs Pim2-KO), resolve the Fig S6 n=3/n=5 discrepancy, review the fraction-ID mapping, then rerun build/validation/manifest/provenance and independent review before any `datasets/` contribution.
