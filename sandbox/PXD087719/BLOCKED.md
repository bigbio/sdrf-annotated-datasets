# PXD087719 - BLOCKED (no SDRF built)

Reason: 72 runs are named Sample 1-18, A/B, with and without a suffix R (some with "dil" or "Exp3"). No accessible
source says which sample number is which construct (NRP1 WT, delta-PDZ, any control), which fraction (whole cell or
enriched vesicular pool), which biological replicate, or what A/B and R are.

Checked: PRIDE record and protocols, file list, a Mascot .dat header (COM= empty), raw-file sequence headers of four runs
(no sample annotation), Europe PMC, the bioRxiv API abstract.

Unblocks with: the bioRxiv preprint 10.64898/2026.11.27.769453 (CC BY; Mitchell et al. 2026) if its methods or
supplement give the run key, or a sample sheet from the submitters. The full text could not be fetched: Europe PMC
returned HTTP 500 and bioRxiv answered HTTP 429 (rate limit) on three tries. A person can open it in a browser.

Also to check then: PRIDE describes HUVEC-like "umbilical artery endothelial cell" samples; confirm the cell source and
the immunoprecipitation / biotin pull-down used.
