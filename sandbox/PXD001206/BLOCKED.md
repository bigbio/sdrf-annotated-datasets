# PXD001206: blocked, no SDRF built

Northern bobwhite (Colinus virginianus), 2-amino-4,6-dinitrotoluene (2A-DNT), LCQ Deca XP Plus.
Publication: PMID 26251320, DOI 10.1186/s12864-015-1798-4 (PMC4545821).

## What is established
- Paper: four biological replicates each of male kidney, female liver and male liver, at 0 and
  30 mg/kg-d 2A-DNT (24 tissue samples), four differential detergent fractions each, trypsin.
- Deposit: 101 Thermo RAW files. Most are named `<id>_1` to `<id>_4`; a few (for example
  `1.RAW`, `4A.RAW`, `252A.RAW`) have no fraction suffix. Ids carry suffixes such as `A`, `AK`,
  `AL`, `K`, `L`.

## What is missing
No public source read here maps a file-name id to tissue, sex or dose. Organism part, sex and the
study factor therefore cannot be set for any run. Reading `K`/`L` as kidney/liver, or grouping ids
by number, would be a guess.

## What was tried
- PRIDE project record and full file list: protocols give the design only, no sample sheet.
- Paper full text (PMC open-access bucket): design only, no animal ids.
- Deposited `*_cp.outlier.txt` search outputs (six read): scan lists per id, no group labels.
- First 64 KiB of each of the 101 RAW files: instrument method and file paths; no group,
  tissue, sex or dose text found.
- Supplements: the objects named MOESM1/MOESM2 in the PMC bucket are the publisher's article
  XML, not the tables; the Europe PMC supplementaryFiles call returned HTTP 500;
  static-content.springer.com is refused by this session's network policy.
- Companion transcriptomics (GEO GSE59910): www.ncbi.nlm.nih.gov and the ArrayExpress file host
  ftp.ebi.ac.uk are refused by the network policy, so its sample names were not read.

## What would unblock it
A table from the authors (or in the supplement, if it has one) giving, for each file-name id, the
tissue, sex and dose, and saying what the files without a fraction suffix are.
