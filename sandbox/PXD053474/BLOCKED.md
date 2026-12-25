# BLOCKED: PXD053474 DDA set - whole-cell Kla F1-2 run unexplained

The DIA SDRF of this accession is in `datasets/PXD053474/`. The 24 DDA runs are not.

## Why

`20240110-Whole-cell-Lactylation-F1-2.raw` sits next to `...-F1.raw`, `...-F2.raw` and `...-F3.raw`.
No source read says whether it repeats fraction 1, pools fractions, or is something else. The PEAKS
export numbers the four files 1-4 in input order; the DIA set of the same preparation has F1-F3 only.
Neither a fraction identifier nor a technical replicate can be stated for it.

## The draft here

`PXD053474-dda.sdrf.tsv` numbers F1, F2, F3 by file name. The F1-2 row has the source name
`unresolved_HCT116_wholecell_Kla_F1-2`; its fraction 1 and technical replicate 1 are placeholders.

## Unblock

An author statement of what the F1-2 run is (sample, fraction, injection).
