# PXD029456 — sandbox draft (NordicSDRF israel-smallest-20)

**Status:** draft in `sandbox/`; not promoted to `datasets/`.

## Open point

Review failed: bait/control, instrument (HF vs Plus), and DDA evidence gaps

## Campaign notes

# PXD029456: sandbox annotation

This ten-run SDRF covers every PRIDE RAW file and passes `parse_sdrf validate-sdrf -t ms-proteomics -t human -t cell-lines --use_ols_cache_only`, with a warning that Sulfopin is absent from the local NCIT/EFO cache. It **failed independent review**. Keep it in the sandbox; do not treat it as an approved contribution.

The review found three important issues:

1. The paper describes the background run as a nonbiotinylated RNA control. The draft has no bait/control distinction.
2. The PRIDE project record names Q Exactive HF; the paper's RNA pull-down Methods names Q Exactive Plus. The exact instrument for these RAW files needs confirmation from their metadata or the submitter.
3. The draft asserts data-dependent acquisition, but the reviewed accession-specific evidence does not establish that acquisition mode for these files.

The local `evidence.json` maps every claim to its source. `review.json` contains the independent hash-bound findings. Source project and file JSON are in the ignored `scratchpad/PXD029456/` directory; their PRIDE endpoint URLs are recorded in the manifest.
