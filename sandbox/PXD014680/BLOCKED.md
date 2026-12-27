# PXD014680: not ready (failed independent review)

The SDRF here failed the second independent review, after one repair pass.

## Open finding (important)

`comment[chromatography duration]` (both rows) holds the programmed LC runtime from `LCParms.txt` (120.02 min, 7201.2 s).
The template defines it as the observed retention-time span. The deposited MaxQuant `msScans.txt` spans 0.0071167 to
120.02 min over 7574 MS scans, i.e. 7200.8 s.

## Minor open findings

- The `comment[label]` conflict text in the evidence manifest says the paper and the Table S4 title name labels; neither does
  (the SDRF values are supported by Figure 5a and the Table S4 intensities).
- `characteristics[disease]` is `not applicable`; the specification gives `normal` for healthy material.

## What would unblock it

Set the duration to `7200.8 s` with the scan table as its source, fix the two minor points, and pass a new independent review.
The evidence manifest names the artifact under `datasets/`, the path the file takes once promoted.

Public evidence: https://www.ebi.ac.uk/pride/archive/projects/PXD014680 ; PMID 31951383 ; https://doi.org/10.1021/acs.analchem.9b03604
