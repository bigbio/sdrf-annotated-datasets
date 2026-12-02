# PXD038706 — sandbox draft (NordicSDRF israel-smallest-20)

**Status:** draft in `sandbox/`; not promoted to `datasets/`.

## Open point

Review failed: FCCP treatment ontology mapping

## Campaign notes

# PXD038706: sandbox annotation

This nine-run SDRF maps every PRIDE RAW file through two deposited file keys: three low-light *Chlamydomonas reinhardtii*, three high-light *Chlorella ohadii*, and three low-light *Chlorella ohadii*. The [study paper](https://onlinelibrary.wiley.com/doi/full/10.1111/tpj.16241) confirms three biological repeats per group, state-II induction, Q Exactive HF, and DDA Top18 HCD. The linked [preparation method](https://onlinelibrary.wiley.com/doi/full/10.1111/tpj.15232) supports trypsin. All nine RAW files are covered exactly once.

The corrected SDRF passes `parse_sdrf validate-sdrf -t ms-proteomics -t plants --use_ols_cache_only`, with a warning that `FCCP` does not resolve in the permitted NCIT/EFO treatment vocabularies. **The second independent review failed on that ontology issue.** This remains a sandbox draft, not an approved annotation. `review_initial.json` and `review.json` contain both hash-bound review reports.

The deposited file keys and PRIDE JSON are cached in ignored `scratchpad/PXD038706/`; their exact source URLs are in `evidence.json`. The large search-output archives were not available for extraction, so modification settings and mass tolerances are omitted.
