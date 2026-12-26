# PXD076293: sandbox draft, not for datasets/

Unknown: The H9c2 phosphoproteomics has no stated n. "n = 3 independent experiments" is the qPCR of Supplementary Figure 5D, "n = 3 per group" refers to the rats, and "with 3 replicas" of Supplementary Figure 5 covers model validation (staining, histology, qPCR), not the MS. The run index in the file names does not show independence.

State: characteristics[biological replicate]. PXD076293.sdrf.tsv: 6 of 6 rows set to "not available". Source names and all other cells are unchanged and nothing is collapsed; numbered source names do not assert biological independence.

Read: Full text of PMC13243507 and Supplementary files 1-16; the deposited file list.

Would resolve it: A statement from the authors or submitter (or a sample sheet) saying which independent culture or experiment each of C1-C3 and T1-T3 comes from.

Validation: parse_sdrf rejects "not available" in characteristics[biological replicate], so this file cannot sit in datasets/.

Any earlier PASS review in the provenance record covers the previous content, not this one.
