# PXD036596: not ready for datasets/

Sample identity unresolved.

## Latest review of PXD036596 (FAIL)
FAIL: LP1_pool is given its own source name and biological replicate 6 although its composition is documented nowhere, and the study's treatment comparison is not encoded (only opaque codes LP1/LP2/LP3).

- **blocker** (row source name LP1_pool (6_LP1_pool_R6_384.d): source name, characteristics[biological replicate], [pooled sample], [sample group]): The pool's members are unknown. It may be a pool of the five LP1 animals (then not an independent biological sample or replicate 6) or of other animals. A distinct source name and replicate 6 assert an independent sample that no source supports. Correction: document the pool composition from a source; otherwise the accession is blocked.
- **important** (characteristics[sample group], factor value[sample group], characteristics[treatment], all rows): The codes LP1/LP2/LP3 are copied from file names, not inferred treatments, but no source maps them to saline, NP-6A4 or NP-6A4+PD123319, nor states that they are the three treatment arms. The SDRF therefore cannot express the study comparison. Correction: take the key from the supplement, the Spectronaut condition setup or the submitter.

