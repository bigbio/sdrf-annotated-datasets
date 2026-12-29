# PXD063462 blocked

Reason: The deposit holds LFQ-benchmark runs (105 of 288 distinct run names in the raw-data archives) labelled Exp01-Exp05 in their file names. The paper describes five human/yeast/E. coli mixes numbered 1-5, gives their composition only as a bar chart (Fig. 4a), and no source read states that file label Exp0N is LFQ Mix N or which proteome proportions those runs hold. Matching Exp numbers to mix numbers would be an inference from file names and figure order.
Unblock: Submitter states, per Exp01-Exp05 label (or per run), the mix and its human:yeast:E. coli proportions.

## Checked
- PRIDE project record and file list (14 zip files; no SDRF or sample table).
- Full text and supplementary PDF and figures of PMID 41452136 (PMC12809002).
- File listings of the deposited zips (read by HTTP range requests); no design or sample-table file seen.
- One .SSMetaData and one acquisition log of an Exp05 run, and one DIA-NN log of the LFQ search: none seen to state the mix composition. Other per-run metadata files were not opened.
