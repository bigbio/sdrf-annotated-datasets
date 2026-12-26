# PXD063938: blocked, the run-to-sample map is not public

Age-related liver proteome of Casp2+/+, Casp2-/- and Casp2C320S male mice at 3, 12 and >18 months
(n = 6 per genotype and age group, 54 diaPASEF runs `P4539_01` to `P4539_54`).
Publication: PMID 41477850, https://doi.org/10.1126/sciadv.aeb2571 (PMC12757054).

No SDRF is provided because nothing public says which run belongs to which genotype and age.

## Checked

- PRIDE project record and file list: names carry only a project number, a sample number and an acquisition number.
- Paper text, supplementary PDF (Figs. S1 to S8) and main Fig. 8: no sample labels.
- Supplementary Datasets S1 to S4: S4(ii) lists a score per animal under its genotype and age, but without any run or sample ID.
- `SampleInfo.xml` of all 54 `.d` folders: `SampleID` is `P4539_NN` with an empty description (`P4539_18` reads
  `P4539_18_loadtest_95` and `P4539_27` reads `P4539_27_diluted_120`); no genotype or age.
- `analysis.tdf` `GlobalMetadata` of one run: `SampleName` is `P4539_01`, description empty.
- `DIANN_libfree.zip`: the DIA-NN log lists only the run paths; no design or annotation file is in the archive listing.

Neither the file numbering nor the protein abundances were used to assign groups.

## What would unblock it

A table from the submitters giving, for each of `P4539_01` to `P4539_54`, the genotype, the age group and
(if available) the animal ID.
