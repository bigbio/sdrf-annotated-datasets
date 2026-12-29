# PXD088985

Reason: no-sample-map. The six raw files cannot be assigned to the control or poncirin group.
Unblock: the submitter supplies a raw file to condition and biological replicate table, plus the enzyme and DIA-NN parameters.

Checked:
- PRIDE record and file list: https://www.ebi.ac.uk/pride/archive/projects/PXD088985 (3+3 design stated, no mapping)
- report.pg_matrix.tsv and report.pr_matrix.tsv: columns are FPEP250010474-1A to -479-1A only
- Raw header and trailing bytes of all six files: no group name in the strings read (autosampler positions Y:E7-E9 and Y:F1-F3 do not establish groups)
- GEO https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE358874 (same study, RNA-seq only: PNR0_1-3 and PNR1_4MIC_1-3, no link to the proteomics codes)
- Europe PMC, Crossref and web search: no publication found
- No annotation of this accession on the main branch of the corpus

Numbering order (474-476 control, 477-479 treated) is a plausible guess but is not evidence and was not used.
