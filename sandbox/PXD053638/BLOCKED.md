# PXD053638: partially annotated

Reason: replicates-unknown. The 14 histone PTM DDA sample runs (WTR1-7, c10R1-7) cannot be assigned biological replicates, and the 5 QC_DNMT3L runs of the same analysis have no stated composition.
Unblock: a run-to-sample table from the submitter giving biological and technical replicate for each DDA run and the material of the QC_DNMT3L runs.

Reason: metadata-missing. The composition of the DIA QC runs QC2, QC3 and QC4 is not stated.
Unblock: a statement from the submitter of what was injected as QC2-QC4.

## State

PXD053638.sdrf.tsv covers the 12 DIA (Scanning SWATH) immunoprecipitation and IgG control runs (of 34 deposited runs).

## What was checked

- PRIDE record and file list; no publication linked and none found.
- metadata_MSDAP.xlsx (covers only the DIA runs).
- GEO GSE270955 / GSE330599 and sibling deposit PXD055233 (chromatin proteomics, a different experiment).
- DNMT3L.ProgenesisQIPArchive: the file listing shows 7 runs per condition (WT, c10, c17, TR, T+R, ER, E+R) plus QC sets; the members are password protected and were not opened.
- Raw headers of two DDA runs (WTR1, c10R7): no replicate or sample comment among the extracted strings.

## Search settings for the DDA runs, for a later annotation

From F003553_9PTM.xml (Mascot 2.8.2): enzyme Arg-C (histones were propionylated before digestion; verify the physical enzyme against the protocol); fixed Propionyl (K) and Propionyl (N-term); variable Acetyl (K), Butyryl (K), Citrullination (R), Deamidated (NQ), Dimethyl (K), Formyl (KST), Lactylation (K), Oxidation (M), Trimethyl (K); precursor 20 ppm, fragment 50 ppm. The error-tolerant search F003480_ErrT.xml also lists Methyl (KR). Instrument: ZenoTOF 7600; 20 min gradient.
