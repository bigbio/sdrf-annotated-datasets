# PXD016328 - BLOCKED (not MS proteomics: RNA oligonucleotide MS)

Reason: the dataset is LC-MS/MS of RNA oligonucleotides, not of proteins or peptides. Crude
human HAP1 cellular tRNA (RNA fraction under 200 nt) was digested with RNase T1, analysed in
negative ion mode and searched against mature tRNA sequences with NucleicAcidSearchEngine
(NASE). It is outside the scope of SDRF-Proteomics, so no SDRF was built.

Unblock: a maintainer decision that RNA oligonucleotide MS belongs in this repository,
together with an SDRF template that can describe it (RNase digestion, RNA modifications,
negative ion mode).

PRIDE labels the record "Shotgun proteomics"; the protocols and files contradict that label.

## Established

- PRIDE title and protocols describe human cellular tRNA, RNase T1 digestion and NASE search.
- Paper: Wein et al. 2020, Nat Commun 11:926 (PMID 32066737, PMC7026122). It cites this
  accession as its "human tRNA" dataset.
- mzTabNA of clone1_rep1: NucleicAcidSearchEngine 2.4.0-develop-2019-05-07, 23 RNA
  modifications as variable modifications.
- Database hg19-mature-tRNA_TargetDecoy.fasta: 840 RNA sequence entries (targets and decoys).
- Deposit: nine mzML.gz files (clone1-3, rep1-3), nine idXML, nine mzTabNA and the FASTA.
  No vendor raw file is deposited.

## Sample-file map (not the blocker)

The paper and PRIDE protocol give three biological replicates, each run in technical
triplicate (100 ng per injection). File names read clone{1-3}_rep{1-3}; reading clone as the
biological replicate and rep as the technical replicate fits that design. The nine mzML
headers name source files 20181121a_HAP1_tRNA_19.raw to _27.raw, in clone then rep order,
acquired 22-23 November 2018 in negative scan mode.

## Discrepancy to note

The mzML headers give the instrument as Q Exactive (as does the PRIDE instrument field); the
PRIDE sample processing protocol says Q Exactive HF.

## Public evidence

- https://www.ebi.ac.uk/pride/archive/projects/PXD016328
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2020/03/PXD016328/
- https://doi.org/10.1038/s41467-020-14665-7
