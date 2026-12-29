# PXD036782: held in sandbox (incomplete)

## Reason
The two SDRFs cover 48 of the 72 deposited raw files. The 24 runs `20200922_Sara_sucinyl_E02_S01..S06_IP1/IP2_01/02` have no row: no public source maps S01-S06 to cell lines, and neither the publication nor the deposited MaxQuant output uses them.

Both SDRFs passed independent review for the rows they contain.

## What would unblock it
A submitter statement or run sheet giving the cell line (and replicate) behind S01-S06, or a maintainer decision to accept an annotation limited to the published analyses. `parameters.txt` names the search folder `E03_2020_Dec_2nd_replicate`, so the E02 runs are probably an earlier biological replicate.

## Other open points
- NAT is not defined by the authors: its genotype is `not available` and its H838 background is inferred.
- Reading total-proteome -1/-2 as the duplicate immunoprecipitation is inferred.

## Public sources
- https://www.ebi.ac.uk/pride/archive/projects/PXD036782
- https://doi.org/10.1002/cac2.12427 (PMID 37139660, PMC10354410)
