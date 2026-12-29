# PXD047581: sandbox draft, not for datasets/

Unknown: No source says how the numbered samples of the nuclear and mitochondrial proteomics relate to each other. The MS section of the paper (2.5: HCAECs cultured in T-150 flasks and exposed to CPP-P, CPP-S or PBS) gives no n or replicate statement; "n = 3 wells per group" belongs to the separate 6-well experiment of section 2.2. The index in file and FragPipe experiment names does not show independence.

State: characteristics[biological replicate]. PXD047581-mitochondria.sdrf.tsv: 16 of 16 rows set to "not available". PXD047581-nucleus.sdrf.tsv: 14 of 14 rows set to "not available". Source names and all other cells are unchanged and nothing is collapsed; numbered source names do not assert biological independence.

Read: Full text of PMC10816121 and its supplements; the deposited file names and FragPipe tables.

Would resolve it: A statement from the authors or submitter (or a sample sheet) saying which culture flask or independent experiment each numbered sample comes from.

Validation: parse_sdrf rejects "not available" in characteristics[biological replicate], so these files cannot sit in datasets/.

Any earlier PASS review in the provenance record covers the previous content, not this one.
