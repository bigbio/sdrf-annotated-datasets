# PXD037906: BLOCKED

Reason: no-sample-map - none of the 432 raw files can be tied to a sample. Raw names carry only a facility job number and a running number (for example 230216_AA-5855_60.raw), no deposited design table, mqpar.xml or summary.txt exists, and the 27 deposited MaxQuant protein tables name experiments but not raw files.
Unblock: the submitter deposits the MaxQuant experimentalDesignTemplate.txt, summary.txt or mqpar.xml of each of the 27 analyses (or a run sheet giving, per raw file: cell line, genotype, treatment, experiment, replicate, fraction or gel slice, SILAC state).

## What was checked

- PRIDE project record and full file list: 432 raw files and 27 MaxQuant protein tables; submission type PARTIAL; `references` empty.
- Column headers of all 27 tables (PXD037906.search_experiments.tsv): experiment names such as WT1, KO2, DSP+1, 8bmito-3 and complexome slices 01-60 (L/H pairs). No raw file name is given.
- First 4 KB of all 432 raw files (PXD037906.raw_header_seqrow.tsv): the sequence-row strings give vial position, acquisition method and file path; no sample name, ID or comment naming a sample was seen.
- Publication (Anderson et al., EMBO Reports 2023, PMC10398661, doi:10.15252/embr.202256430): only the abstract was read. Europe PMC full text and supplementary files are not served (not open access), the PMC page returned a reCAPTCHA challenge and the publisher link returned HTTP 503. Its Methods and supplement therefore remain unread.
- The dataset is not in datasets/ or sandbox/ of the local repository copy.

## Observations that do not establish a mapping

- Jobs AA-5748 and AA-5855 have 120 runs each, together as many as the 240 slice experiments of the four complexome tables (60 each). Nothing states which job or running number is which cell line, replicate or slice.
- Other jobs have 3 to 36 runs. Run counts, running numbers and vial positions were not used to assign samples or replicates.
- The non-complexome tables list 242 experiment columns against 192 other raw files. Whether tables share runs or some runs are not deposited is not established.

## Other open points

- A later SDRF needs separate files per design: affinity enrichment, label-free proteomes, sodium carbonate and MG132 fractions, and SILAC complexome.
- The PRIDE data processing text describes label-free quantification and does not mention SILAC, while the complexome tables carry L and H columns.
- The record lists three instruments (Orbitrap Fusion Lumos, Orbitrap Eclipse, Q Exactive); the assignment per run was not established.

No SDRF was written.
