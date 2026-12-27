# PXD012097: BLOCKED (not MS proteomics)

## Reason

The dataset is LC-MS/MS of RNA oligonucleotides, not of proteins or peptides. Crude human
HAP1 cellular tRNA (RNA fraction under 200 nt) was digested with RNase T1, analysed in
negative ion mode and searched against mature tRNA sequences with NucleicAcidSearchEngine.
It is outside the scope of SDRF-Proteomics, so no SDRF was built.

PRIDE labels the record "Shotgun proteomics". This is a submitter dropdown, and the
protocols and files contradict it.

## Evidence checked

- PRIDE record: https://www.ebi.ac.uk/pride/archive/projects/PXD012097
  (title, sample and data processing protocols; no linked publication).
- PRIDE file list: HAP1_tRNA.mzML.gz, HAP1_tRNA_FDR10.idXML, HAP1_tRNA_FDR10.mzTabNA,
  hg19-mature-tRNA_TargetDecoy.fasta. No vendor raw file is deposited.
- mzTabNA header: NucleicAcidSearchEngine 2.4.0, 26 RNA modifications as variable
  modifications. The FASTA entries are tRNA sequences.
- mzML header (first part of the file): source file 20181019b_HAP1_tRNA_eight_14.raw,
  negative scan, instrument term Q Exactive. The PRIDE protocol says Q Exactive HF.
- Publication of the same study (Wein et al. 2020, doi:10.1038/s41467-020-14665-7). It does
  not cite PXD012097. Its human tRNA dataset is PXD016328.

## Relation to sibling accessions

- PXD012095 is the same project's yeast NME1 lncRNA dataset (also RNA MS). It has a
  different organism and different files, so the two are not duplicates of each other.
- PXD012088 is unrelated (Bothrops snake venom proteomics, a different laboratory).
- PXD016328 (human tRNA, nine runs, three biological replicates) is the published dataset
  for this experiment type. The source file names and acquisition dates in its nine mzML
  headers (20181121a series, 22-23 November 2018) differ from the single PXD012097 run
  (October 2018), so it is a different acquisition, apparently an earlier one that the
  paper's deposit replaced. PXD016328 is also RNA MS.
- No directory for PXD012097 or PXD012095 exists in datasets/ or sandbox/.

## What would unblock it

A decision by the maintainers that RNA oligonucleotide MS belongs in this repository,
together with an SDRF template that can describe it (for example RNase digestion, RNA
modifications and negative ion mode).
