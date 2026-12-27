# PXD005840 - in sandbox after two failed review rounds

The sample-to-file map is established (deposited `Samplenumberlist.csv`, all 36 raw files). The SDRF is here only
because the campaign rule moves a dataset to `sandbox/` after two failed independent reviews.

- Round 1 (FAIL): instrument given as Q Exactive; all 36 raw headers say Q Exactive Plus. Fixed.
- Round 2 (FAIL): the proliferating state of the HepaRG cells was not recorded. `characteristics[cell state]` was added
  afterwards; **this last change has not been independently reviewed**.

Open minor points from round 2: cell type (`not available`, PRIDE says hepatocyte) has no recorded conflict; disease,
sex and Cellosaurus accession cite another SDRF of this repository (PXD038007) instead of a primary source
(api.cellosaurus.org was not reachable); some search-setting claims cite one of the 36 files; the DMSO vehicle is not
named in the SDRF.

## What would unblock it
A fresh independent review that passes, then move the three files to `datasets/PXD005840/`.
