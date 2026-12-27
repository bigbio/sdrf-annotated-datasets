# PXD042965: BLOCKED (one curation gate; all 15 runs are annotated)

## Reason
The only remaining blocker is the `label` check of `sdrf-tools rules`, on all three SDRF files. The PRIDE record registers iTRAQ, and the
record and paper Methods mention TMT/iTRAQ labeling and high-pH fractionation. The rule has no override.

Label free is confirmed by MS2 spectra of four runs (KO1, b5, ko3, S6), checked by the external reviewer (PXD042965.review.md): no
iTRAQ or TMT reporter series, while the His and y1-R control ions are present. For the other 11 runs it rests on the deposit structure
(one raw file per sample, one abundance or intensity column per sample). The reviewer dismissed the rules blocker on this evidence.

## What would unblock
A maintainer accepts label free despite the rules check, or the submitter corrects the PRIDE quantification method and protocol.
The pull request text should state the dismissal and its evidence.

## Other findings from `sdrf-tools reconcile` (false positives)
- `disease_on_control_runs` (PXD042965): the check reads only the first disease value; WT rows are `normal`.
- `organism_contradicted` (complex): the complex was purified from human HEK293F cells; recorded as a conflict in the manifest.

A second fresh review of the repaired files found no other blocker or important finding, but FAILED all three
stems on this label check. It also saw no reporter series in b5, KO2 and ko5. Until the label gate is settled the
files belong in the sandbox.
