# PXD011816: BLOCKED (no iTRAQ channel-to-sample map)

No SDRF was built, and no evidence manifest or provenance record was written.

## Reason
The liver samples form one iTRAQ 8-plex of eight pools (6C_1, 6C_2, 18C_1, 18C_2, 6T_1, 6T_2, 18T_1, 18T_2;
3 pigs each). No source read states which reporter (113, 114, 115, 116, 117, 118, 119, 121) carries which pool.
Listing order in the paper is not a channel map, and neither are the reporter ratios in the search output.

## Second gap: one searched run is not deposited
The query titles at the end of F001310.dat cite D_1.WIFF to D_20.WIFF, including D_12.WIFF. None of the five
archives contains D_12.wiff or its scan file (Rawdata_1 holds only D_1, D_10 and D_11). The raw data are therefore
incomplete even with a channel map.

## Sources checked
- PRIDE record PXD011816 and its file list (5 tar.gz archives, F001310.dat); no sample sheet.
- Sibling records PXD011828-PXD011831 (protocols and file lists): no channel assignment.
- Publication PMID 32260483, PMC7232346, doi 10.3390/microorganisms8040518: full text and Figure 1 (sample
  names such as Infected_liver6_replicate_1, without reporters).
- Europe PMC supplementaryFiles: supplement tables S1-S3, additional files 1-7 (docx text, xlsx sheet names and
  shared strings): no channel assignment. Supplement figures S1-S4 (images) were not opened; their legends
  describe a plasmid map, an UpSet plot, PRM validation and soft-power analysis.
  The publisher's supplement link returned HTTP 403.
- F001310.dat (first 3 MB and last 3.6 MB only): parameters, quantitation section (ratios against 113, no sample
  names) and query titles. The middle of the file was not read.
- Text strings of the headers of D_1, D_6, D_13, D_17 and D_20 .wiff: sample name "Sample1", no channel map.
- Europe PMC search for the accession and for related pig/Toxoplasma papers by the authors: no other paper citing
  PXD011816 was returned. The related 2019 transcriptome paper (PMID 31333663) and the cited protocol paper
  (He et al. 2016a) were not read.
- The paper links no code or data repository other than ProteomeXchange.

## What would unblock it
A statement from the submitters or authors of the reporter assigned to each of the eight pools in the liver
8-plex (for example the BGI project report for the iTRAQ labelling), and deposit of D_12.wiff and D_12.wiff.scan.

## Established so far (partial files)
- PXD011816.fractions.partial.tsv: 19 wiff files (D_1 to D_20 without D_12), from complete listings of the five
  archives. Reading D_n as fraction n is an inference from the name; the paper reports 20 SCX fractions.
- PXD011816.samples.partial.tsv: the eight pools, channel left as "not established".
- PXD011816.technical.partial.tsv: instrument and search settings (Mascot 2.3.02, F001310.dat; search file
  2_liver.mgf; one missed cleavage).

## Other points for a later annotation
- Database: the paper and PRIDE say UniProt; the search output used ncbi_sus_scrofa_redundance_20180518.
- Cysteine alkylation is described only for the PRM experiment; the iTRAQ search used fixed carbamidomethyl.
- Wiff headers give TripleTOF 5600, January 2015 acquisition and method S_iTRAQ_65min_8ul_lwl.
