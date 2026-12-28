# PXD012344 - BLOCKED (fractions bundled in multi-run archives)

Dataset: maize (Zea mays) seedling roots, inbred lines Chang 7-2 (drought tolerant) and TS141 (drought sensitive), 20% PEG 6000 versus water control, two biological replicates each, one iTRAQ 8-plex, 20 high-pH fractions, TripleTOF 5600.

Reason: the only raw data are five tar.gz archives (about 1.8 to 2.0 GB each), while the Mascot output names 20 fraction runs (P170059_1 to P170059_20.wiff). Each archive holds several runs (first members: Rawdata_1 has _1, Rawdata_2 has _13, Rawdata_3 has _17, Rawdata_4 has _20, Rawdata_5 has _6). An archive row has no single fraction identifier, the .wiff names are not deposited files, and the archive membership of the other 15 runs was not established (listing it means reading all five archives, about 9 GB, which exceeds the download limit of this run).

Unblock: the submitter deposits the .wiff/.wiff.scan pairs individually (or one archive per fraction). Alternatively a curator lists the five archives and the corpus accepts rows that name runs inside a bundle.

Ready for a later build (from the paper, section 4.4 and 4.1):

| channel | line | condition |
|---|---|---|
| iTRAQ113, iTRAQ114 | Chang 7-2 | 20% PEG 6000 |
| iTRAQ115, iTRAQ116 | Chang 7-2 | control |
| iTRAQ117, iTRAQ118 | TS141 | 20% PEG 6000 |
| iTRAQ119, iTRAQ121 | TS141 | control |

Search settings (Mascot result file header): Trypsin; 0.05 Da precursor, 0.1 Da fragment; fixed Carbamidomethyl (C), iTRAQ8plex (N-term, K); variable Oxidation (M), iTRAQ8plex (Y). The PRIDE experiment types (top-down, gel-based) disagree with the trypsin and HPLC fractionation workflow in the protocols.

Checked: PRIDE record and file list, FTP directory, full text (PMC6600177), first 3 MB of each raw archive, gzip size trailers, the Mascot result file (streamed, not stored).

https://www.ebi.ac.uk/pride/archive/projects/PXD012344
