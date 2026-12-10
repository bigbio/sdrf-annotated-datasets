# PXD077759 — acquisition method and MS subtype key needed

The accession-bound [PRIDE project](https://www.ebi.ac.uk/pride/archive/projects/PXD077759) describes serum proteomics of 20 healthy people and 60 people with multiple sclerosis: 20 each with RRMS, PPMS, and SPMS. Its 80 deposited RAW filenames split exactly into 20 `H` and 60 `MS` names, but do not identify the three MS subtypes.

One deposited RAW archive was inspected by byte range; see `annotations/evidence/PXD077759/raw_method_inspection.md`. Its embedded method identifies Bruker ImpacTEM/otofControl, conflicting with the accession's `timsTOF` field. The numeric scan-mode value has not been authoritatively mapped to the DDA/DIA term required by the SDRF template, and one inspected run cannot establish all-run consistency.

Needed to approve an SDRF: the actual acquisition category for all 80 runs, the correct instrument identity, and a run-to-RRMS/PPMS/SPMS key if the published subtype comparison is to be represented. No SDRF is approved for this accession.
