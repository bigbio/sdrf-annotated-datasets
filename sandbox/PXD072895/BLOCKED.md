# PXD072895 annotation blocked

PXD072895 (Toxoplasma gondii proteomics in paediatric anterior uveitis granulomas, Egypt; CCHE-57357; publication pending, no DOI/PMID) deposits 10 SCIEX TripleTOF 5600 runs (`.wiff` + `.wiff.scan`): `231016-SP0076-1..4` and `240724-SP0097-01..06`, with ProteinPilot `.group` outputs (plain and `-Homosapiensdb`) for each. Label-free DDA.

No defensible run -> sample key exists:
- **Run-to-sample map:** the record says 60 granuloma samples were PCR-screened and 30 were B1-positive, but not which patients, how many were analysed, or which of the 10 runs is which. File names are instrument job IDs only, in two batches (Oct 2023 and Jul 2024), with no group, condition or patient code.
- **Sample type conflict:** PRIDE organism parts list both "granuloma cell" and "blood serum"; the text mentions only granuloma samples. Per-run material is unknown.
- **Organism:** the species field says Toxoplasma gondii ME49, but the samples are human paediatric ocular granulomas. Whether the human search (`-Homosapiensdb.group`) was applied to all runs is not documented.
- **Paper:** none linked ("publication pending"). The PRIDE sample protocol has no digestion, enzyme, alkylation or acquisition details. PRIDE says "no PTMs" and ProteinPilot settings are not readable as text.
- **Submitter files:** FTP has only wiff, wiff.scan and group files; no sample metadata, README or checksum text.

**Evidence checked:** PX PROXI full record; PRIDE v3 project record (the PRIDE API worked); the full FTP listing. `.group` files are ProteinPilot binaries and were not opened.

**To unblock:** the submitter's run -> patient/sample table (and sample type, enzyme, alkylation), or the published paper. ProteinPilot `.group` headers might name the sample, which was not checked.
