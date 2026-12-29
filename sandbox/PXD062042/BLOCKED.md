# PXD062042: held in sandbox

## Reason
The SDRF failed its second independent review. Two important findings on `comment[modification parameters]` are open; both come from the deposited `XiSearch_HZ_CZstar_RECQL5_BS3_Xi1.8.6.csv`:

1. Carbamidomethyl (C) is marked `MT=Variable`, but every cysteine occurrence in the search output is carbamidomethylated, so it behaves as fixed. The paper and PRIDE text say "variable"; no search configuration is deposited.
2. The hydrolysed BS3 monolink (+156.0786, `Xlink:DSS[156]`, UNIMOD:1020) was searched (S, T, Y and peptide N-terminal position) but is not listed.

## What would unblock it
- Set carbamidomethyl to `MT=Fixed` (recording the text's "variable" as a conflict), add the monolink, update the manifest `mods` claim and sources to cite the XiSearch CSV, then pass an independent review.
- Separately, the submitters should confirm which complex these runs contain: the paper assigns this accession to EC*-RECQL5, but the search results contain CSB, UVSSA, CSA, DDB1 and ELOF1 and no SPT4/SPT5, and the paper's source data names different runs.

## Public sources
- https://www.ebi.ac.uk/pride/archive/projects/PXD062042
- https://doi.org/10.1038/s41594-025-01586-6 (PMID 40624163, PMC12440807)
