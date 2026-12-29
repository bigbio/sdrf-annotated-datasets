# PXD015856 - aRNase J pull-downs (P. abyssi)

Status: repaired after a FAIL review, awaiting re-review (REVIEW_PENDING_EXTERNAL); dataset is for sandbox/ (see BLOCKED.md).

- SDRF: PXD015856-aRNaseJ.sdrf.tsv, 36 rows x 34 columns, template ms-proteomics v2.0.0.
- Samples: 12 pull-down lanes (P1-P12), 3 gel pieces each (A, B, C as fractions 1-3).
  - aRNase J-His6 bait, untreated: P2, P6, P10.
  - aRNase J-His6 bait, RNase A + DNase I: P3, P7, P11.
  - beads-only controls (nuclease state not available): P1, P4, P5, P8, P9, P12.
- Checks: parse_sdrf passes (warnings: no technical replicate column; one ontology parent check needs a live lookup); sdrf-tools rules no finding; structure OK; reconcile no disagreement.

## How the sample map was derived
- Bait against control: aRNase J (Q9V076) has 340-452 spectra per bait lane and 1-7 per control lane in the X!Tandem results.
- Nuclease: inferred. AubA 6/7/8 spectra in P2/P6/P10 and 0 in P3/P7/P11 (Table S3: 100% nuclease effect); Rrp41 8/8/14 against 2/0/4 (Table S3: 76.78%).
- Fractions: A/B/C differ in protein content. The paper says one gel piece per track; this conflict is recorded as unresolved.
- Bait tag side: C-terminal per PRIDE, Table S3 and the Met1 peptide MWEEINMIK in all bait lanes; the Methods list only an N-terminal vector (recorded as unresolved).

## Open items
- Control nuclease state is not available.
- Replicate numbers are ordinals over independent pull-down assays, in lane order.
- No reagent, strain or technical replicate column.

## Repair after review (SDRF unchanged, evidence manifest only)
- Fraction conflict: rule design, status unresolved, column listed under uncertainties.
- Bait claim accession corrected to Q9V076; tag-side disagreement recorded.
- Uncertainties added for the reconstructed design columns.
- HCD and collision energy 27 now cited from all 36 runs.
- Label claim value matched to the SDRF; version, template, tool and file claims no longer cite the project record for things it does not say.
- Not changed: the value 'none' and the replicate ordinals (listed under limitations).
