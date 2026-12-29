# PXD066727: blocked

Reason: files-missing. The deposit holds no raw or peak-list files, only 243 DIA-NN .mzML.quant intermediates and report.pg_matrix.tsv, so no SDRF row can name a deposited data file.

Unblock: The submitter deposits the Orbitrap Astral raw files (or the mzML files named in report.pg_matrix.tsv), preferably with a table linking each file to participant, study day and sampling clock time.

## Sources checked
- https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD066727 and https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD066727/files/all
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2025/09/PXD066727/ (directory listing), https://ftp.pride.ebi.ac.uk/pride/data/archive/2025/09/PXD066727/submission.px_1, header of report.pg_matrix.tsv
- Full text of PMID 40846907 (PMC12374474), data availability statement: names PXD066727 only

## Notes for a later annotation
- Human blood plasma, 24 healthy men, sampled every 3 h over 24 h (nine time points); Orbitrap Astral, Evosep One, DIA, DIA-NN 1.9.
- Run names look like Plate_participant-DagN-tH, plus Empty wells. No source read states what these fields mean; confirm with the submitter.
- The paper says serum clot activator tubes were used but calls the material plasma; confirm the specimen type.
