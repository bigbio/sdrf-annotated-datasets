# PXD027305: blocked, sample-to-file map not established

Study: Cr3+-binding proteins in HepG2 cells, MALDI-TOF PMF of excised gel spots and bands
(Wang et al., Nat Commun 2023, doi:10.1038/s41467-023-37351-w). Deposit: 8 `.t2d` spectra
(`J1`-`J7`, `K1`, each `_MS_1.t2d`) and 8 matching `.mgf` peak lists. No file is described.

## Why blocked
- Neither the PRIDE record, the paper, its supplements nor the source-data workbook says which
  file is which sample.
- The peak lists contradict "all eight files are HepG2 spots":
  - `K1_MS.mgf` holds all 14 observed masses of Supplementary Table 2 (PMF of **purified** Hsp60)
    within 0.002 Da.
  - `J2_MS.mgf` holds all 4 observed masses of Supplementary Table 4 (PMF of **purified** ATP5L)
    within 0.002 Da.
  - The paper says ATP5B, ATP5L and Hsp60 were overexpressed and purified, and their identity
    confirmed by MALDI-TOF-MS.
- So at most six files can be spectra of the eight HepG2 spots of Supplementary Table 1, and
  nothing shows which material `J1` and `J3`-`J7` are. Matching their peaks against tryptic masses
  of the reported proteins gave weak results that do not assign them.
- The inference for `J2` and `K1` rests on peak-list agreement, not on a statement by the authors.

## What was tried
PRIDE project and file list; full text; supplementary information, peer review file, reporting
summary and source-data workbook; all 8 `.mgf` files; strings of the `.t2d` files (no readable
sample annotation found); tryptic-mass matching against the reported proteins.

## Draft that was not kept
An 8-row SDRF (6 HepG2 rows, 2 purified-protein rows) also failed checks: the `cell-lines`
template rejects `not applicable` in `characteristics[cell line]`, and the curation rules block
`organism part: not applicable` for *Homo sapiens* on the purified-protein rows.

## What would unblock
The authors (or PRIDE) stating, for each of `J1`-`J7` and `K1`, the sample: HepG2 spot or band
(and soluble or insoluble fraction) or a purified recombinant protein. A maintainer decision is
also needed on how to encode purified-protein spectra.

## Known technical metadata
4800 MALDI TOF/TOF (MS:1000658), trypsin, MS scan range m/z 900-4000, label free, Mascot 2.2
against NCBInr, HepG2 treated with 50 uM of the Cr3+ probe for 30 min then UV at 365 nm.
