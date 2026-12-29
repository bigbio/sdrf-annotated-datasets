# PXD050154: not ready for datasets/

**Why it is held:** blocked after repair: one control spanning 8 runs cannot satisfy the structure check without asserting unsupported distinct samples

The text below is the annotating agent's report from before review.

# PXD050154 annotation report (after the single repair pass)

Status: BLOCKED.

- Fixed: comment[modification parameters] now has all six entries on the seven labelled runs; the unlabelled run has Carbamidomethyl and
  Oxidation (other four cells 'not applicable'). Cause: build keeps only the last of repeated columns in runs.tsv; values are now '|'-separated.
  The evidence manifest has one claim per modification value.
- Control identity: no source says how the no-detergent control was divided among mixtures. All nine control rows are now one source,
  liver_urea_control (same lysate, same condition), with characteristics[pooled sample] 'not available'. No distinct control samples are asserted.
- Why blocked: with one control source over eight runs, sdrf-tools structure fails (duplicate-row-coordinate). No numbering of
  comment[technical replicate] satisfies both its rules (one value per data file; 1..n within a sample) beside single-run detergent pools.
  Per-mixture control names pass structure but assert unsupported distinct samples. The column is left out rather than filled with invented numbers.
- parse_sdrf validate-sdrf (live and --use_ols_cache_only), schema-check, manifest-coverage, rules and reconcile pass; record digest matches.
  convert-openms fails (no dimethyl label support). See PXD050154.validation.txt.
- To unblock: an author statement on the control preparations, or a maintainer decision on how a shared reference across runs should be written.
- Other open items: mass tolerances and reducing agent not available; labels renamed by script after build; not re-reviewed.
