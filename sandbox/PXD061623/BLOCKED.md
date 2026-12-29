# PXD061623: BLOCKED

No SDRF was built. Two facts needed for it cannot be established from public evidence.

## Reasons
1. Cell line identity. The PRIDE record, the publication abstract (PMID 40849584), the eight run headers
   (SampleInfo.xml) and the deposited Census files name no cell line. The record speaks of "TFE3-RCC cells"
   and, for other experiments, organoids. `characteristics[cell line]` cannot be filled, and it allows no
   reserved word. The cell lines used in other papers of the same group are not evidence for these samples.
2. Replicate structure. The files are shNC-1..4 and ShLGI3-1..4. No source says whether these are four
   cultures or preparations per arm, or repeat injections of fewer. The deposited MSstats input
   (census_labelfree_out_20577_msstat_input.txt) labels BioReplicate 1,2,1,2 across the four runs of each
   arm. The Census files group all four runs of an arm as "replicates". Neither establishes biological
   replicates, and they do not agree on a structure. The number and identity of shRNA constructs is also
   not stated.

## Sources tried
- PRIDE record and file list; all 8 SampleInfo.xml; analysis.tdf and method files of shNC-1.
- Census config, headers of the stat and peptide tables, full MSstats input, retention_time_shifts.csv (head).
- Europe PMC: not open access, no full text, no supplement. Unpaywall: closed, no repository copy.
- Publisher article page and supplementary file URLs: HTTP 503. figshare: no item for the DOI.
- GEO search (LGI3 AND TFE3): no record.

## What would unblock
The Methods of doi:10.1038/s41388-025-03553-3 (or a statement from the submitters) giving:
the cell line (or organoid) used for the shNC/shLGI3 proteomics, the shRNA construct(s), and whether
the four runs per arm are independent biological replicates.
