# PXD030373 annotation report

Status: BLOCKED by a curation rule, not by missing data. A complete SDRF (18 runs) is next to this file.

Top-down CZE-MS/MS (ECD followed by CID) of a mixture of purified bovine and equine standard proteins on an Agilent
6545XT Q-TOF: six CID potentials, three runs each.

## Why it is here
- The samples are commercial purified proteins. No source states the tissue they came from.
- `sdrf-tools rules` accepts organism part `not applicable` for Bos taurus only with material type `synthetic`. The
  specification reserves `synthetic` for synthesized material, so that value would be wrong here. The first
  independent review rejected it.

## State of the SDRF
- `parse_sdrf validate-sdrf` (ms-proteomics, vertebrates, top-down), `sdrf-tools structure` and the review script of
  this repository pass. `sdrf-tools rules` reports the one blocker above.
- The first review confirmed files, design, acquisition settings and modifications. Its findings were repaired
  (material type removed, precursor tolerance not applicable). The repaired file has not been reviewed again.

## What would unblock it
A curation decision for purified natural protein standards, or the source tissue of the Sigma-Aldrich products. Then
review the file again and move it to `datasets/`.
