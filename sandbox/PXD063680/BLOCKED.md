# PXD063680: blocked, no animal-to-group map

Fecal proteomics of C57BL/6 male mice (control, NAFLD diet model, NASH diet plus DSS model); Synapt G2-Si, HDMSE.
Publication: https://doi.org/10.1002/prca.70047

## What is established

- 27 deposited raw archives (`LP_ENEA_NASH_<n>_<date>_<A|B|C>.raw.rar`): nine numbers (2, 3, 4, 6, 7, 8, 10, 11, 12)
  with three injections each.
- The PRIDE record states three groups, with three mice per group digested for proteomics.

## What is missing

No source read says which number belongs to which group. The group is the variable the study compares, so no
SDRF was built. Group membership was not inferred from the numbering.

## What was tried

- PRIDE project record and file list (https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD063680): no design or sample sheet.
- Europe PMC: abstract only for the publication; no open full text.
- Publisher page, DOI resolver, Crossref and Unpaywall: refused by the session network policy, so the article and
  any supplement were not read.
- Deposited `perpride.mzid` and `.mgf`: spectrum titles carry run names only; no study variable or group was found.
  The search also lists runs for numbers 1, 5 and 9, which are not deposited.
- Raw `_HEADER.TXT` of several runs (numbers 2, 10, 11, 12): `Sample Description` is the same text,
  `1a5 +  EColiHi3 50ofmoli`, in each one read; it names no group. Not all 27 headers were read.

## What would unblock it

A table from the article or its supplement, or from the submitters, giving the group of each of the numbers
2, 3, 4, 6, 7, 8, 10, 11 and 12, and confirming that the number identifies the mouse and A, B, C the injections.
