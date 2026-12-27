# PXD070929 - BLOCKED (sample-to-run design not established)

"A compendium of PD-1 signaling in human T-cells" (human, timsTOF Pro, label-free DDA PASEF).
Record: https://www.ebi.ac.uk/pride/archive/projects/PXD070929

## Reason

No public source says what any run is. The deposit has 464 raw files in four groups,
named only by workflow and a letter-number code:

| group in file name | raw files | codes | files per code |
|---|---|---|---|
| Phos (phosphoproteome) | 112 | 55 (A1-D13) | 2 (B12 has 4) |
| PD1 (PD-1 affinity purification) | 112 | 56 (A1-D14) | 2 |
| Prot (total proteome) | 112 | 56 (A1-D14) | 2 |
| SHP2 (SHP2 affinity purification) | 128 | 64 (E1-E64) | 2 |

For every run the following are unknown:

- the condition (stimulation, PD-1 ligation, time point; antibody or isotype-control IgG for the
  affinity purifications);
- the biological sample and replicate (whether letters are replicates, numbers are conditions, or
  whether the two files per code are reinjections or preparation replicates);
- the cell material (the record lists both Jurkat cells and T cells and assigns neither to a run).

The record gives no time points, treatments or replicate numbers in its protocols. The data
processing text mentions filtering on "5/8 valid values in at least one condition", which does not
say which runs form a condition. Grouping codes into samples or conditions from the names, the
plate positions or the measured intensities would be invention, so no SDRF was built.

## What was checked

- PRIDE project record and complete file list; no publication, DOI or reference is linked.
- The four deposited result tables (STY_79.9663.tsv, combined_protein_PD1IP.tsv,
  combined_protein_SHP2_IP.tsv, combined_protein_Total_Proteome.tsv): columns are named by run
  only, with no condition or replicate labels. No search parameter, FragPipe manifest or design file
  is deposited.
- Bruker SampleInfo.xml from six raw files (at least one of each group), read by range request:
  Description is empty; SampleID repeats the run name; only position and instrument method are added.
- Europe PMC (accession, title, preprints, author query), web search, GEO, Zenodo and BioStudies:
  no paper, preprint, supplement, repository or companion transcriptome series with this design
  was found. GEO GSE239586 (PMID 39021788) is a separate, published Jurkat reporter RNA-seq study
  with its own design and does not describe these runs.

## Other points for whoever resumes

- The SHP2 affinity purification is not described in the sample processing protocol (it names only
  the PD-1 capture with nivolumab and an IgG control).
- The data processing text lists oxidation of Met, N-terminal acetylation and phosphorylation of
  S/T/Y as fixed modifications, which looks like a description error; confirm the FragPipe
  parameters. Iodoacetamide alkylation is described but carbamidomethylation is not listed.
- The submission is PARTIAL. STY_79.9663.tsv has columns for two runs (Phos D14, positions S3-A7
  and S3-A8) that are not in the file list, and has none for one deposited run
  (Phos B12, S3-A2).

## What would unblock it

A per-run sample table from the submitters or from a publication or preprint: file name, cell type
(Jurkat line or primary T cells), stimulation and PD-1 condition, time point, antibody or control
IgG, biological replicate and technical replicate; plus the FragPipe parameter files.
