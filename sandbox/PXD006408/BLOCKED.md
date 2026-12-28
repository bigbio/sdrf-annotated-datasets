# PXD006408: BLOCKED

Reason:
The study is a TMT6plex comparison of WT and Mtor-ZcKO mouse ovulated oocytes (30 high-pH fractions, one raw file each), but no source says which TMT channel holds which sample. The number of samples per genotype is not stated either. Without this map no row can carry a true source name, genotype or label, so no SDRF was built.

Sources checked:
- PRIDE record and file list (30 raw files and one zip).
- Paper full text (PMC6003357) and SI Appendix from Europe PMC: methods say only that aliquots were TMT labelled and combined, and that ratios between the two groups came from reporter intensities (Libra algorithm). Table S5 lists fold changes only.
- Deposited zip: mqpar.xml, parameters.txt, summary.txt and proteinGroups.txt from the MaxQuant output (no experimental design, no reporter-ion columns); no design or sample sheet in the zip listing.
- GEO series: the paper cites GSE98497 and GSE98548 as RNA-seq data; PRIDE also links GSE114126, whose brief record is RNA-seq. No code or data repository with a sample layout was found in the paper.
- sdrf-tools channel-evidence: bundle built from the paper and record; neither names a channel.

Unblock:
Ask the corresponding authors or the PRIDE submitter for:
1. The sample in each of TMT126, 127, 128, 129, 130 and 131, including unused channels.
2. Whether channels of the same genotype are independent oocyte pools (biological replicates) or aliquots of one lysate.
A Libra condition file or a reporter-intensity export with named channels would answer item 1.
Do not infer the map from reporter intensities (for example from MTOR abundance).

Already established, for the future SDRF (see technical.tsv and the evidence manifest):
Mus musculus, C57BL/6J background, ovulated oocytes; LTQ Orbitrap Velos; DDA with CID and HCD; Trypsin/P; Carbamidomethyl (C), TMT6plex (K, N-term) fixed; Oxidation (M), protein N-terminal Acetyl variable; 6 ppm / 0.5 Da; fractions 1-30.
