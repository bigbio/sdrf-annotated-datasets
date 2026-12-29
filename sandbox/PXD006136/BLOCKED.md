# PXD006136: BLOCKED

## Reason
The experimental group of each run cannot be established.

- The 12 deposited SWATH runs carry only the codes C2, H2, Z1 and Z2 (suffix 1-3).
- The deposited MarkerView files (`20141021_ZW_Jiacan_SWATH_120min_84ug_6group-{Proteins,Peptides}.mrkvw`)
  show a six-group analysis: C1, C2, H1, H2, Z1, Z2. No group label or description was found in them.
- The PRIDE record names UV-B treated mulberry leaves (BUM) and moracin N (BNM) groups and no code.
- README.txt on the PRIDE FTP is a file list only. The three .wiff files read (IDA, C2-1, H2-2)
  carry sample name and vial position, no group description.
- The publication (PMID 28556443, doi 10.1002/pmic.201600383) is closed access. Europe PMC holds only
  the abstract and no supplementary files, Unpaywall and Semantic Scholar list no open copy, and the
  publisher page returned HTTP 403.

Reading C as control, Z or H as a treatment, or 1 and 2 as time points or infection states would be a guess.
Whether the suffixes -1, -2, -3 are biological replicates or re-injections is also not stated.

## What would unblock
The full Methods section and supplement of the paper, or a statement from the authors, that
1. defines C1, C2, H1, H2, Z1 and Z2 (treatment, BmNPV infection status, time point, control);
2. says whether -1, -2, -3 are independent biological samples, and how many larvae each pools;
3. explains the two acquisitions in the H2-2 file (which one was analysed);
4. says whether the C1 and H1 runs are deposited anywhere.

## Partial files
`samples.draft.tsv` and `technical.draft.tsv` (inputs for `sdrf-tools build`; no factor value). No SDRF was built.
