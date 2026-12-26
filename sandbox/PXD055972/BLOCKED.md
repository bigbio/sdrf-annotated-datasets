# PXD055972: not ready for datasets/

The text below is the annotating agent's report.

# PXD055972: BLOCKED

AXIN1 knockout vs vector control in Hepa1-6 (mouse; 4 vs 4 runs) and THP-1 (human; 3 AXIN1-KO vs 2 control runs), label-free LTQ (per PRIDE), no SDRF built.

Why: the replicate design has no source. The PRIDE protocol says only that 5x10^6 cells were harvested and sent to a core for label-free proteomics; it contains no replicate count or culture design. The paper (Signal Transduct Target Ther 2024, PMC full text read) has no proteomics methods section and mentions the data only in the data-availability statement, which cites a different accession (PXD055574). File suffixes _1.._4 do not establish independent biological replicates, and the unequal THP-1 groups (3 vs 2) cannot be explained from any source. The PRIDE structured fields are contradictory (top-down proteomics, iTRAQ, label-free text, LTQ). The per-run .xlsx and two summary .xlsx result files were not mined for design because they hold results, not sample design.
Would unblock: a methods statement of n per group and the culture/preparation design (and instrument, acquisition and search settings).
