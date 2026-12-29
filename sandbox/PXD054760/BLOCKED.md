# PXD054760 — BLOCKED

`PXD054760` is held for sandbox/blocked handling because the run-to-sample/genotype mapping is incomplete and the draft SDRF is not ready for contribution to `datasets/`.

## Reason

- **Status:** draft SDRF **15 rows × 32 columns** (`ms-proteomics@2.0.0`, `vertebrates@1.1.0`) covering all 15 deposited raw files; deterministic validation passes with documented warnings; no review/PASS is claimed.
- **Missing timsTOF run-to-genotype map (blocker):** the paper reports a proximity-dependent biotin identification (proximitome) experiment comparing Itgb1-floxed (WT) versus Itgb1-KO mouse kidney fibroblasts (n=3 each) on timsTOF Pro, and PRIDE deposits six `.d.7z` runs named `sample01-06`. No deposited or published table maps `sample01-06` to WT versus Itgb1-KO, or even proves the six are the proximitome subset versus the paper's other mouse timsTOF experiments. The raw HyStar report only repeats Sample ID = filename. `proteinGroups_4442.txt` has **18 LFQ columns (01-18)** for only 6 deposited raw files and no `mqpar.xml`/experimental-design mapping; its columns 1-3 and 16-18 show the expected proximitome WT/KO profiles but cannot be linked to raw filenames. `characteristics[sample group]` and `factor value[sample group]` are therefore `not available` for rows 10-15.
- **Extra uncharacterised QE run:** `20220218_coreQEP2_BaSt_LC12-19_SA_Orbi4128_Sample01.raw` uses `InSolutionTotalProteome.meth` (140-min program) unlike the eight `Orbi4130_Sample01-08.raw` cell-surface files (`InteractionProteomics_sensitive.meth`, 85-min program), is absent from `proteinGroups_4130.txt`, and is not described in the paper. Its condition/sample group is `not available`.
- **QE cell-surface grouping inferred:** `proteinGroups_4130.txt` has 8 LFQ columns; LFQ clustering/known C48S-down markers split columns 2,3,4,7 (EGFP-USP12WT) versus 1,5,6,8 (EGFP-USP12C48S), with raw Sample01-08 mapped sequentially to columns 1-8 assumed (no author design table). Recorded as uncertainty. Paper Methods says three 6-cm dishes while Fig. 1J legend says n=4 biological replicates; 8 LFQ columns match 4+4, so biological/technical replicate columns were omitted rather than fabricated.
- **Other documented gaps:** no deposited MaxQuant parameter file, so precursor/fragment tolerances are `not available`, Acetyl position is uncertain, and `parse_sdrf convert-openms` stops on `not available` precursor tolerance; `comment[chromatography duration]` is `not available` (only programmed gradients/method durations exist, not observed max-min spectrum RT spans); timsTOF dissociation method and single collision energy are `not available`; PRIDE `identifiedPTMStrings` conflicts with PRIDE protocol/paper modification list (recorded resolved conflict); paper QE MS2 resolution 30,000 vs raw header method XML 15,000.

## Needed to unblock

Author mapping of timsTOF `sample01-06` to genotype/condition (and confirmation of experiment identity), identity/condition of `Orbi4128_Sample01.raw`, QE run-to-group design (WT vs C48S) and the MaxQuant `mqpar.xml`/search settings.

## Files

- `BLOCKED.md` — this note
- `PXD054760.sdrf.tsv` — local draft artifact (15 rows × 32 columns), preserved for reference only
- `PXD054760.evidence.json` — local draft evidence manifest (schema-valid)
- `PXD054760.provenance.json` — initial annotate entry only; no review entry
- `PXD054760.report.md` — full report
- `PXD054760.validation.txt` — deterministic validation commands/outputs/exit codes
