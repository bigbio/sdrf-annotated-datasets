# PXD028247 - BLOCKED

Reason: no-channel-map - iTRAQ study (A549 control vs AK2-KO); no public source says which reporter channel holds which sample or replicate.

Unblock: the submitter provides the channel-to-sample table (condition and biological replicate for 113-118, status of 119 and 121) and confirms whether runs 01-16 are fractions of one mixture.

## Public sources checked
- PRIDE record and full file list (16 wiff/wiff.scan pairs, one protein summary, one FDR workbook): https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD028247
- Paper: PMID 34630090, PMC8493805, doi 10.3389/fphar.2021.714365 (no channel design)
- Publisher supplement DataSheet1.docx (primers and figure legends only)
- BioStudies S-EPMC8493805 DataSheet1.docx: unrelated study's file; Europe PMC supplementaryFiles returned HTTP 500
- Deposited ProteinSummary (ratios 114-118 over 113; AK2 near 1 in all, so channels cannot be told apart) and FDR workbook (no sample information)
- Run 20210820_01.wiff text strings (iTRAQ method name and sample name only)

## Other discrepancies
- Spectrum Mill is stated; the deposited tables are ProteinPilot-style.
- PRIDE lists SWATH MS; the study is iTRAQ.

No study with this PMID or accession was found in datasets/ or sandbox/.
