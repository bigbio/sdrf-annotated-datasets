# PXD082528: blocked, no public TMT channel to sample map

## What is known

- Human cholangiocarcinoma (CCA) study of the SFK inhibitor NXP900 (PRIDE record, Pandey lab).
- Preprint: doi:10.64898/2026.01.21.699926. Journal article: doi:10.1158/1078-0432.CCR-26-0849.
- Deposit: 12 fractions of one global proteome set (`CCA_NPX900_GP_FN01_IO25.raw` to `FN12`),
  one phosphotyrosine run (`HuCCT1_NXP900_pY_120min.raw`), `Global_MaxQuant.zip` and
  `pY_MaxQuant.zip`.
- Both MaxQuant outputs (version 1.6.17.0) report 16 reporter channels, numbered 1 to 16.
- Raw file headers (two files read): Orbitrap Exploris 480, DDA TMT method
  `TMT_120min_HCD34_DDA_120K_45K`.

## What is missing

Which cell line, treatment, time point and replicate is in each of the 16 channels, for both the
global set and the phosphotyrosine set.

## What was searched

- PRIDE record and file list: no design file or sample sheet.
- MaxQuant `summary.txt`, `parameters.txt` and protein table headers in both archives: no experiment
  or channel names.
- The first 60 kB of one global fraction and of the pY file: no sample description.
- `sdrf-tools channel-evidence`: only the PRIDE record was available to it.
- Europe PMC: the journal article is subscription only (abstract read), and no full text of the
  preprint is served there. The bioRxiv site is not reachable under this session's network
  settings, so **the preprint and its supplement were not read**.

## What would unblock it

- Reading the preprint and its supplementary tables, if they give the channel layout, or
- a channel table from the submitters for the global and pY sets.
