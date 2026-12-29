# PXD044019 - BLOCKED (no SDRF built)

Human and mouse aorta, DIA-PASEF, timsTOF. Likely paper: Tang et al., Nat Cardiovasc Res 2025, doi 10.1038/s44161-024-00603-z (PMID 39809927); the link rests on topic and authorship, PRIDE lists no reference.

Established:
- 63 zipped .d folders (54 human, 9 mouse: LEF, MFN, NOTCH x3) and lfq.proteins-54.csv.
- The CSV has 54 area columns: 22 "B*", 22 "T*", 10 "N*".
- Folder names and SampleInfo.xml carry only run labels (zjj_dia_N, zjj20210126_N).

Reason: no source maps human-aorta_1..54 to the CSV sample names or to a patient group. Assigning them by file order would be a guess (run labels are not contiguous and include values such as 28_1 and 29_2).

Not read: the article and its supplement/source data (Springer Nature returned HTTP 503 on every attempt from article and static-content URLs; no PMC copy; figshare search found nothing). Retry these first: they are the likely place for the sample table and the mouse group definitions.

To unblock: the sample table linking human-aorta_N to sample ID and group, and definitions of the mouse codes LEF, MFN, NOTCH.
