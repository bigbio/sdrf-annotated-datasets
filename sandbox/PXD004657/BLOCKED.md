# PXD004657: not promoted to `datasets/`

## Reason
The second independent review passed three of the four SDRF files and failed one. The annotation procedure allows one
repair pass and one second review, so the dataset stays in `sandbox/` as a whole: moving only the passing files would
leave one deposited run unannotated in `datasets/`.

| file | rows | second review |
|---|---|---|
| PXD004657-TiO2.sdrf.tsv | 21 | PASS (2 minor) |
| PXD004657-unenriched.sdrf.tsv | 24 | PASS (1 minor) |
| PXD004657-TiO2-SILAC.sdrf.tsv | 4 | PASS |
| PXD004657-unenriched-SILAC.sdrf.tsv | 2 | FAIL (1 important) |

The four files together cover all 48 deposited raw files.

## Open finding
`PXD004657-unenriched-SILAC`, `characteristics[enrichment process]` (Exp6): the deposited supplemental table says
"in solution digest, TiO2", while the SDRF treats the run as unenriched and the evidence manifest records no conflict.
The reviewer judged the SDRF value itself likely right (file name `SILAC_try`, no "Ti" in the header sequence name,
9 of 557 identified sequences phosphorylated).

## What would unblock it
Add an `uncertainties` entry (or an unresolved conflict) for that column to
`PXD004657-unenriched-SILAC.evidence.json` with the table value and the facts above, mention it in `limitations`,
record a `revise` provenance entry and get that file reviewed again. The SDRF does not need to change.

## Open minor findings
- TiO2 and unenriched, `characteristics[dose]`, Exp40-42: the paper's 2.87 uM, 2 h Far1-Venus purification is a
  candidate and should be named under `uncertainties`; `not available` can stay.
- TiO2, claim c33: it cites a supplemental-table column for the Exp40/41 TiO2 runs, but the table does not mention
  TiO2 for them; cite the file names only.
- The SILAC light/heavy culture conditions of Exp6 and Exp7 (Exp8 inherits them) are not reported in any source read.
