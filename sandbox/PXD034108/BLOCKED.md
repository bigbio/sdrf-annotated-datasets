# PXD034108 - BLOCKED (no run-to-sample map for the 24 PRM runs)

## What is established
- Bos taurus cotyledon; pregnancy-associated glycoproteins purified by multi-step FPLC, run into a gel, in-gel trypsin digestion, DTT reduction and iodoacetamide alkylation; spiked with E. coli beta-galactosidase digest (PMID 36149860, doi:10.1371/journal.pone.0271057).
- Targeted PRM on a TripleTOF 5600+ with Eksigent nanoLC 425 and microPac columns, 30 min 5-35 % acetonitrile gradient (paper Methods; PRIDE record).
- Six purified pool samples were analysed by MS (one early, one mid, three late, one afterbirth, per the six sample sections of supplementary Tables S1-S12), each glycosylated and PNGase F deglycosylated, each with two technical replicates. 6 x 2 x 2 = 24 runs, matching the 24 deposited .wiff/.wiff.scan pairs.
- The acquisition metadata inside the 24 .wiff files gives a vial number per run. A-n and B-n were injected from the same vial (12 vials), which is consistent with A and B being the two technical replicates of 12 preparations.

| vial | runs (file suffix) | stage / glycosylation state |
|---|---|---|
| 8 | A01, B01 | not established |
| 17 | A02, B02 | not established |
| 26 | A03, B03 | not established |
| 35 | A04, B04 | not established |
| 44 | A05, B05 | not established |
| 53 | A06, B06 | not established |
| 62 | A07, B07 | not established |
| 71 | A08, B08 | not established |
| 80 | A09, B09 | not established |
| 89 | A10, B10 | not established |
| 98 | A11, B11 | not established |
| 107 | A12, B12 | not established |

## Why it is not annotated
No source says which vial holds which pool sample or whether it was deglycosylated. In all 24 .wiff files the sample name is the same generic string (*Sample+bgal+PepstainA). Paper text, supplementary files S1-S4, the deposited spreadsheet and the deposited MaxQuant files (which belong to the shotgun runs, samples L1-L7) name no PRM run. No Skyline document or exported area table is deposited. Assigning stage and treatment from vial order or from the L1-L7 naming of the shotgun data would be invention. Peak areas were not re-extracted from the .wiff.scan files to fit them to the published figures; that would be a reconstruction, not a documented map.

Reason: the stage and deglycosylation state of each of the 24 PRM runs cannot be established from public information.
Unblock: the submitter or corresponding author provides a table of vial or file suffix (A01-B12) to pool sample (stage, which late pool) and glycosylation state, or deposits the Skyline document with annotated replicate names.

## Sources
- https://www.ebi.ac.uk/pride/archive/projects/PXD034108
- https://europepmc.org/article/PMC/PMC9506649
- https://doi.org/10.1371/journal.pone.0271057 (supplementary files s001-s004)
- https://www.ebi.ac.uk/pride/archive/projects/PXD027383 (shotgun data of the same study)
