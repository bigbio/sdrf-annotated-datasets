# PXD057033: BLOCKED

## Reason
Which condition each run belongs to is not established by public evidence (review round 1, blocker).

- The publication (doi:10.3389/fendo.2024.1383520) and the PRIDE data processing protocol describe proteomics of two arms, control and diabesity (100 mM glucose plus 25 uM cholesterol together), in biological triplicates.
- The deposit holds control1-3, glucose1-3 and cholesterol1-3 (first one spelled cholestrol1) and no diabesity file.
- The archive names are the submitter's own condition labels and the only per-run statement. Nothing else found corroborates them.
- Instrument sample names and vial order (Worklist.xml) do not reproduce the labels: SM20-22 A1-A3, SM40-42 A4-A6, SM30-32 A7-A9, SM50-52 B1-B3, sm60-62 B4-B6, sm70-72 B7-B9, sm80-82 C1-C3. Controls are SM2O, SM3O, SM50; glucose SM51, SM52A, sm72; cholesterol sm80-82.
- No file, sample name or table links a run to a biological replicate.

## Also checked
Sample information and worklists in all nine archives (no condition, group or description fields filled), the supplement (DataSheet1: control and diabesity only) and the article text.

## What would unblock it
A per-run sample sheet from the submitter: condition and biological replicate for each of the nine archives, and where the combined glucose+cholesterol samples are.

## Partial files (not for submission; sandbox at most)
PXD057033.sdrf.tsv, .evidence.json, .provenance.json, .report.md. Treatment, disease, source name and biological replicate values in the SDRF are provisional. The acquisition and technical columns were supported by the review.

## State of the repair pass
- Findings 3 (conflicts now marked unresolved) and 4 (PRIDE modification noted) are addressed in the evidence manifest, along with the vial order.
- Findings 1 and 2 remain open. `not available` for biological replicate fails template validation, so the provisional numbers stay.
- No `revise` provenance entry exists: `sdrf-tools provenance append` refuses one when the SDRF is unchanged ("nothing changed since entries[1]"). The record still ends with the FAIL review.
