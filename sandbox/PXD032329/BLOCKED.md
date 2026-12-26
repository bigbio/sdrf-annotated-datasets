# PXD032329: held (duplicate deposit of PXD032310)

## Reason

All 57 files of [PXD032310](https://www.ebi.ac.uk/pride/archive/projects/PXD032310) are also in PXD032329 with
identical names, sizes and checksums; PXD032329 adds only `data_analysis.R`. The study publication
(Uliana et al., Mol Syst Biol 2023, PMID 36896621, PMC10090947) is linked on PXD032310 and cites that accession.
Annotating PXD032329 as a dataset would curate the same data twice.

## What would unblock it

A maintainer decision on which accession carries the annotation (PXD032310 is the one the paper cites).

## The SDRF files here

`PXD032329-interactor.sdrf.tsv` and `PXD032329-phospho.sdrf.tsv` (24 rows each) can be moved to that accession.
`parse_sdrf validate-sdrf` passes with warnings. The independent review found no wrong SDRF value and matched
both files to the paper's Dataset EV6 (24 of 24 runs each), but returned **FAIL** because the evidence manifests
had missed the publication. The manifests were not repaired, so their statements that no publication is linked
and that the antibody is not named are wrong. Still to do:

- Cite the paper and Dataset EV6 (`MSB-19-e11024-s011.xlsx`) in the evidence manifests, then review again.
- Antibody: custom rabbit antibody against the YAP1 C-terminal peptide TLEGDGMNIEGEELM.
- Record that the knockouts are incomplete: about 45% residual RHOA, and 15% residual STK4 in the STK3/4 knockout.
