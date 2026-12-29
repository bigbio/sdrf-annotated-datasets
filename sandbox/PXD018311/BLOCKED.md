# PXD018311: not ready for datasets/

**Why it is held:** second review FAIL: sample type values are not the PRIDE terms (quality control sample, study sample), an easy fix for a person; one repair pass used

The text below is the annotating agent's report from before review.

# PXD018311

Status: REVIEW_PENDING_EXTERNAL. 33 rows, 43 columns; ms-proteomics 2.0.0, vertebrates 1.1.0.
Kidney and brain mitochondria of Coq9+/+ mice, control vs 1% beta-RA, 5 per group, plus one pool of all samples (6 QC injections, 7 high-pH fractions). Run-to-sample map from "Samples identification.txt" inside the deposited SEARCH.rar (read with the system libarchive via range requests).
Validation: parse_sdrf (live and cache), structure, openms, rules, schema-check, manifest-coverage pass. reconcile: Trypsin/P vs "trypsin" (search setting kept, conflict recorded).

Open points
- Paper describes only kidney proteomics; brain is supported by PRIDE and the sample table.
- Sex not stated. Precursor tolerance not written. Supplements not downloadable (MDPI 403).
- organism part is repeated (same value) for single-tissue samples because the pool needs two values ("not applicable" is blocked by the curation rules).

Repair after review: TCEP now PRIDE:0000609; pool rows are "mito_pool", pooled sample "pooled", biological replicate "pooled", genotype/disease/treatment "not available"; hpHRP label updated.
