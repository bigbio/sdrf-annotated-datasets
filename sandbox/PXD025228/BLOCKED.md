# PXD025228 - BLOCKED (no TMT channel-to-sample map)

## What is established
- Human MLL-r AML global proteomics, TMT 11-plex, SPS-MS3, Orbitrap Fusion Lumos. 24 raw files (esf_2981.raw to esf_3004.raw) are the 24 pooled high-pH fractions of one multiplex: they are the input files of the deposited search wp-esf_095_f24_20190929.
- Study design (PRIDE record and Methods): MV4;11, MOLM13 and OCI-AML2 cells treated 5 h with DMSO, thalidomide 10 uM, lenalidomide 5 uM, pomalidomide 1 uM or iberdomide/CC220 0.1 uM, with or without 5 days of VTP-50469 50 nM beforehand.
- Deposited search settings (pep.xml summary, Proteome Discoverer 2.2.0.388, SequestHT): trypsin, 2 missed cleavages, precursor 10 ppm in the search node (20 ppm in the spectrum-file node, 20 ppm in the Methods), fragment 0.6 Da; fixed TMT6plex (K, peptide N-term) and carbamidomethyl (C); variable oxidation (M), deamidation (N,Q), phospho (S,T,Y), protein N-terminal acetyl, Met-loss, Met-loss+acetyl. Digestion used Lys-C then trypsin.

## What is missing
- No source read states which cell line(s), and whether VTP-50469 pre-treatment, this multiplex (wp-esf_095) contains. The sibling deposits share the same title and protocol.
- No source read states which of the 11 TMT channels holds which treatment or replicate.

## Sources checked
PRIDE record and file list; the deposited pep.xml (summary header and a text search of the file, which carries no reporter intensities or channel names); the first 3 MB of esf_2981.raw (embedded sample ID is only wp-esf_095; no sample names seen in the strings read); the paper's full text; Supplementary Tables 1-8 (Table 2 gives per-cell-line fold changes per comparison, no channels); the Figure 2 and Extended Data Figure 3 source-data workbooks; the sibling PRIDE records PXD025227 and PXD025229-PXD025232, PXD025271, PXD025272.
Matching reporter intensities to the published fold changes would be an inference of the channel map, not evidence for it, and was not done.

Reason: the cell line / pre-treatment of this plex and its channel-to-sample map are not published.
Unblock: the submitter provides, for wp-esf_095 (esf_2981-esf_3004), the cell line, VTP-50469 pre-treatment status, and the treatment and replicate in each of the 11 TMT channels.

## Public evidence
- https://www.ebi.ac.uk/pride/archive/projects/PXD025228
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2022/03/PXD025228/wp-esf_095_f24_20190929.pep.xml
- https://doi.org/10.1038/s43018-022-00366-1 (PMID 35534777, PMC9404532)
- https://pmc-oa-opendata.s3.amazonaws.com/PMC9404532.1/NIHMS1788564-supplement-Supplementary_Tables_1-8.xlsx
