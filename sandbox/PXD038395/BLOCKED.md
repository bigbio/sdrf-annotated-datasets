# PXD038395 - BLOCKED

**Project:** CRISPR-Cas9 genetic screen leads to the discovery of L-Moses, a KAT2B inhibitor that attenuates Tunicamycin-mediated neurodegeneration
**Publication:** Pavlou et al., Sci Rep 2023, doi:10.1038/s41598-023-31141-6 (PMC9998435)
**Reason:** in the whole-proteome SDRF, `comment[collision energy]` reads `32 NCE;50 NCE` on all 270 rows, which is stepped-energy syntax for two separate steps (CID MS2 at 32, HCD MS3 at 50). The SDRF in this folder is a draft and must not be used until this is fixed.

## What was checked

- 270 rows: 15 fractions x 18 TMTpro channels, channel map from the deposited labelling sheet; passes the specification check with warnings
- Only the whole-proteome SDRF is in this folder; the acetylome SDRF of this study passed review
- Organism part is arm skin (tissue of origin of the parental iPSC line); neuronal identity is in cell type

## What would unblock it

Set the column to `32 NCE`, record the MS3 energy in the evidence manifest and run a new review.
