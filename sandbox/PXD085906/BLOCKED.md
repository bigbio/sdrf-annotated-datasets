# PXD085906: not ready for datasets/

`organism part` rule rejects `not applicable` for purified protein; needs a curator decision.

## Annotator report
# PXD085906 - BLOCKED (curation rule)
Draft SDRF: 2 rows x 30 columns (ms-proteomics v2.0.0, human v1.1.0). parse_sdrf passes (live and cache-only); schema-check and manifest-coverage pass.
Blocker: `sdrf-tools rules` rejects characteristics[organism part] = not applicable for Homo sapiens. The samples are in vitro kinase-treated cardiac troponin I; no tissue exists or is stated, and naming one would be invented.
Unblocks with: a curator decision on organism part for purified proteins, or the article full text (protein source).
Also uncertain: MSB79569A = no kinase, MSB79570A = Src kinase is inferred from identified proteins (c-Src only in 79570A).
Conflicts recorded: tolerances (mzid 5/10 ppm vs PRIDE 10/20 ppm), fixed-mod flag. Review status: REVIEW_PENDING_EXTERNAL.

