# PXD015976: BLOCKED (file-to-group map not established)

Mouse liver, C57BL/6 males, low-fat or high-fat high-carbohydrate diet with or without PFOS or PFHxS for
29 weeks, SWATH-MS on a TripleTOF 5600 (PRIDE record; PMID 32991729, DOI 10.1093/toxsci/kfaa148).
No SDRF was built.

## What blocks it

The raw files are named by group codes: `H`, `HS`, `HX`, `L`, `LS`, `LX` plus a number. No source that could
be read says which of `S` and `X` is PFOS and which is PFHxS. `H`/`L` matching the two diets and `S` = PFOS,
`X` = PFHxS is a plausible reading, but it is an inference from the letters, and it would set the compared
exposure on 42 of 64 files.

## Real raw files (from the zip central directory)

`58kCal_Data_Raw.zip` holds 64 `.wiff` files: 32 `_Prof` (information-dependent profiling, the files in the
MaxQuant `txt/summary.txt`) and 32 `_SWATH`.

| code | Prof | SWATH |
|---|---|---|
| H | H1, H1R, H2-H5 | H1, H1R2, H2-H5 |
| HS | HS1, HS2 (`HS2_Prof1`), HS3-HS5 | HS1-HS5 |
| HX | HX1-HX5 (`HX2 _Prof`, `HX5 _Prof` contain a space) | HX1-HX5 (`HX2 _SWATH`, `HX5 _SWATH`) |
| L | L1, L1R, L2-L5 | L1, L1R, L2-L4, `LF5` |
| LS | LS1-LS5 | LS1-LS5 |
| LX | LX1-LX5 | LX1-LX5 |

The zip holds no `.wiff.scan` files, so the spectra of these acquisitions appear not to be deposited.

## What was tried

- PRIDE record and file list: design text only; no sample sheet or SDRF.
- `txt.zip`: `parameters.txt` and `summary.txt` list the raw file names; no group names.
- `.wiff` metadata (all members extracted; sample blocks of a few read): sample IDs such as `Sample026`, method and batch file
  names, vial positions; no diet or compound.
- Europe PMC: abstract only. The article (PMC7751193) is not open access and not in the PMC open-access bucket.
- Supplement `kfaa148_supplementary_data.docx` (BioStudies S-EPMC7751193): served from `ftp.ebi.ac.uk`,
  which this session's network policy refuses.
- Publisher, DOI, europepmc.org and NCBI hosts: refused by the network policy.
- Web search: a summary of the article reports groups written as `L + PFOS`, `H + PFHxS` and so on, n = 6 per
  group. It could not be checked against the text and does not define the `S`/`X` file codes.
- Sister deposit PXD015977 (same lab) spells its groups out (`HPFOS`, `LPFNA`), so it does not define `S`/`X`.

## What would unblock it

Any one of: the supplement or Methods of 10.1093/toxsci/kfaa148 (or a thesis) that ties the codes `S`/`X`, or
the individual file names, to PFOS and PFHxS; or confirmation from the submitters. Also to settle then: the
paper's n = 6 per group against five mouse numbers per code here (plus `R`/`R2` repeats for `H1` and `L1`).
