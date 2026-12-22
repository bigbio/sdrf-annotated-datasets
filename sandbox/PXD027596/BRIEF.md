# PXD027596 — sandbox draft (NordicSDRF israel-smallest-20)

**Status:** draft in `sandbox/`; not promoted to `datasets/`.

## Open point

Review failed: DDA evidence + metastatic disease labels incomplete

## Campaign notes

# PXD027596: sandbox annotation

This nine-run SDRF maps all nine accession-scoped PRIDE RAW files to three naïve, three metastatic resident, and three metastatic recruited lung eosinophil samples. The group structure and three individual mice per group are supported by the study paper. `parse_sdrf validate-sdrf -t ms-proteomics -t vertebrates -t oncology-metadata --use_ols_cache_only` exits 0 with a local ontology warning for `C57BL/6`.

**Independent review failed.** The draft remains in the sandbox and is not an approved contribution. The reviewer found:

1. Data-dependent acquisition is asserted without accession-specific evidence for the nine files.
2. The six metastatic rows say disease `not available`, although the paper and PRIDE record describe breast cancer-driven metastasis. This is a known omission in the draft.
3. The supplementary `sdrf-tools check` could not complete because OLS DNS was unavailable. The official offline template validator did complete.

The local `evidence.json` maps claims to PRIDE and [the study paper](https://aacrjournals.org/cancerres/article-pdf/81/21/5555/3085072/5555.pdf). `review.json` has the independent hash-bound findings. Cached project and file JSON are in ignored `scratchpad/PXD027596/`.
