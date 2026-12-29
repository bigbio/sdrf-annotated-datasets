# PXD021344 - BLOCKED (no run-to-sample map)

Human urinary small extracellular vesicles, kidney-transplant study. This accession holds the
separation-method / targeted part: 16 PRM runs, 17 DDA runs and 3 PRM injections of a standard.
Paper: https://doi.org/10.1002/jev2.12026

## Why no SDRF
No public source links a run number to a donor, sample or separation method (ultracentrifugation or
size exclusion). One `source name` per file would invent which runs share a biological sample.

## Tried
- PRIDE record and file list.
- Paper full text, figure 5, supplementary tables s010-s013 (protein lists and PRM target list only).
- Skyline document (no replicate annotations), PRM result CSV, proteinGroups.txt and msms.txt
  (experiments are run numbers only).
- Raw-file headers of five runs (no sample name; vial position only on some).

## What would unblock it
A per-file table: donor, urine sample, separation method, and the identity of sample 17.
