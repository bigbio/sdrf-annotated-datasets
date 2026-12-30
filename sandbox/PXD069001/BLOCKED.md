# PXD069001 - BLOCKED (no run-to-sample map)

Reason: The deposit holds 30 runs named 1TPa to 15TPb, and no source read says which cell line (BRCA1 WT, TN, TR), irradiation dose (0 or 5 Gy) or control (beads only, IFN-alpha) each number is, or what the a and b suffixes are.
Unblock: The submitter supplies the run-to-sample table (number and a/b suffix to cell line, treatment, control type and replicate) and confirms which instrument and method produced the deposited raw files.

## What was established

- Study: ISG15 co-immunoprecipitation interactome in human RPE1 hTERT cells, USP18 depleted by siRNA, DIA-NN label-free. Publication: PMID 43234813, DOI 10.1038/s41467-026-78554-1.
- Design in the paper: RPE1 BRCA1 WT, BRCA1-/- talazoparib-naive (TN) and BRCA1-/- talazoparib-resistant (TR) cells, 0 or 5 Gy IR, two independent replicates; also a beads-only control and IFN-alpha-treated control cells.
- Files: 30 Bruker .d.zip runs and one DIA-NN protein group matrix (TP_ISG15_IPs.pg_matrix.tsv). The matrix columns are the run paths only; they carry no condition names.
- Raw metadata: SampleInfo.xml of the runs inspected (1TPa, 1TPb, 2TPa, 4TPa, 7TPa, 10TPa, 13TPa, 14TPa, 15TPa, 15TPb) has the run name as SampleID and an empty Description. The tray positions follow the run numbering.
- Instrument conflict: the raw metadata of run 1TPa gives timsTOF Pro, dia-PASEF, Evosep 60 samples per day, acquired 2023-01-18. The PRIDE protocol and the paper methods describe an Orbitrap Ascend with a U3000 HPLC and a 60 min gradient. PRIDE lists timsTOF Pro as the instrument.

## Why blocked

- Neither the PRIDE record, the file list, the protein group matrix, the inspected raw metadata nor the article text links a run number to a sample.
- The order of the numbers is not evidence of the order of conditions, and the a and b suffixes do not show whether two runs are biological replicates or repeated injections.
- Supplementary Data and Source Data of the article could not be downloaded (publisher returned HTTP 404). They may contain the map and should be checked first on a retry.

No SDRF or provenance record was produced.

## Public evidence

- https://www.ebi.ac.uk/pride/archive/projects/PXD069001
- https://doi.org/10.1038/s41467-026-78554-1
- https://ora.ox.ac.uk/objects/uuid:4e8172b0-0dad-4012-941a-f8785f377ad6 (article PDF)
