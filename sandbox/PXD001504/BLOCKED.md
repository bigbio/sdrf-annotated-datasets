# PXD001504: BLOCKED

Reason: No public source states which iTRAQ 8plex channel holds which CML patient sample or normal CD34+ sample. Checked: PRIDE record and file list; the paper (PMID 27281222, doi:10.1038/nature18288) and all its supplementary files (Supplementary Tables 1-8, Supplemental Figure 1, table legends); the parameter and ratio blocks of the deposited ProteinPilot XML (first and last 6 MB only); the quantification method of the PXD001502 search file (.msf; channel tags only). Supplementary Table 4 lists the CML samples used for mass spectrometry (Public_ID 2-6) without channels. The ProteinPilot bias ratios of PXD001503 and PXD001504 involve only 113-117, 119 and 121; the paper says one normal sample was removed for poor labelling but not which channel it was.

Unblock: The iTRAQ channel-to-sample table of this CD34+ CML v. normal experiment (channel, patient Public_ID or normal donor, CML/normal, the removed channel). (submitter or authors)

## Notes for a later annotator

- 47 mzXML files of 120 min TripleTOF 5600 runs (CML_Cyto_1-39, 401-40, 48-51, 5600_1, 5600_2, and CML_Cyto_1__2_).
- CML_Cyto_1__2_.mzXML duplicates CML_Cyto_1.mzXML: same size (12131577800 bytes), same source wiff SHA-1, same mzXML footer SHA-1, identical first 6000 bytes, last 600 bytes and a 64 KiB block from the middle. It must not be counted as a second injection.
- Fraction files 41-47 are absent (the submission is PARTIAL). What 5600_1 and 5600_2 are (fractions or repeats) is not stated.
- Search settings in CML_Cyto_1.xml: iTRAQ 8plex (peptide labeled), MMTS, trypsin, 'Biological modifications', 'Phosphorylation emphasis', thorough search; the XML names an Ensembl core 59 FASTA while the paper says UniProtKB/SwissProt.
- Not a duplicate of PXD001503: no shared file name or size; different instrument and acquisition files.
