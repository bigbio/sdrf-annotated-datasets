# PXD025229: IKAROS and MENIN in MLL-rearranged AML (TMT global proteomics)

Reason: no public source read assigns the TMT reporter channels of this set to samples (cell line, treatment, replicate).
Unblock: a channel-to-sample table for PXD025229 from the submitters, or Supplementary Table 2 of doi:10.1038/s43018-022-00366-1 if it names channels and samples.

## Checked
- PRIDE record and file list: 24 RAW files (esf_2131 to esf_2154) and one pepXML. No design or sample sheet.
- Article (PMC9404532): TMT-labelled MV4;11, MOLM13 and OCI-AML2 cells treated with DMSO, thalidomide, lenalidomide, pomalidomide or iberdomide, with and without VTP-50469. No channel assignment, and no statement of which part is in which deposit.
- pepXML header (first 3 MB): one Proteome Discoverer 2.2 search of the 24 files; no channel or sample names.
- Header of esf_2138.raw (first 1.5 MB): method and LC settings; no sample names.
- Supplementary tables not read: the publisher returned HTTP 503, the PMC page a bot check, and the Europe PMC supplement archive had no tables.

## For a future annotation
- Orbitrap Fusion Lumos, SPS-MS3 TMT, LysC then trypsin, 24 pooled high-pH fractions.
- The search output lists more variable modifications (deamidation, phospho, protein N-terminal acetyl and Met-loss) and a 10 ppm precursor tolerance than the written protocol does.
