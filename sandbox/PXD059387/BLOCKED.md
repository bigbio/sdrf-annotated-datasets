# PXD059387: BLOCKED (duplicate of PXD059636)

## Reason
PXD059387 is a second PRIDE deposit of the study already deposited as PXD059636, which is already
annotated in the corpus (datasets/PXD059636/PXD059636.sdrf.tsv, 26 rows).

## What was checked
- PRIDE file API, both accessions: PXD059387 lists 31 files (26 .raw, 1 .index, 2 MaxQuant archives,
  1 FASTA, experimental_design.xlsx). PXD059636 lists the same 31 names with the same byte sizes, plus
  one community SDRF (not used as evidence).
- Content: 65,536-byte ranges at the start, middle and end of each of the 31 files were identical
  between the two accessions (996-B2-3 first range confirmed on a repeat request). Full-file hashes
  were not computed; PRIDE returned no checksums.
- PRIDE record of PXD059387 links px:PXD059636. Same title and project description.
- The publication (PMID 40208874, doi:10.1371/journal.pntd.0012997) Data Availability statement cites
  PXD059636 only.

## Secondary problem (would also block a new SDRF)
experimental_design.xlsx marks 12 of the 26 runs "not used in this study": 847-7 to 847-12 and
996-A1-1..3 and 996-B2-1..3. Its labels give no sample type for them, and no clone for 847-7 to 847-12.
The paper text read here does not describe them.
996-A1C-2 has only an .index file, no .raw.

## What would unblock it
A statement from the submitters or PRIDE that PXD059387 holds different data from PXD059636, or a
maintainer decision that duplicate accessions get their own SDRF. In the second case the identity of
the 12 unused runs is still needed from the authors.

## Notes for maintainers of PXD059636 (not verified in full)
- msmsScans.txt of the experiment 847 search shows CID, ion trap, for the first scans of run 847-1;
  the published SDRF gives beam-type CID (HCD) for that run. Experiment 996 shows HCD, ion trap.
- The design sheet labels 996-B2C-1..3 "EhB2 EV replicate 1..3", while it labels 996-A1C-1..3
  "EhA1 troph replicate 1..3" and assigns the EhB2 EV replicates to 847-2..4. The published SDRF
  treats B2C as trophozoite; this looks like a typo in the sheet but the sheet does not say so.
- Experiment 847 was searched with MaxQuant 1.6.17.0 against a UniProt FASTA (parameters.txt), and
  experiment 996 with MaxQuant 2.0.3.0 against an AmoebaDB FASTA; the paper states only the latter.

## Not read
The supplementary tables: the Europe PMC supplementaryFiles download did not complete (partial archive).
They could matter for the unused runs, not for the duplicate finding.
