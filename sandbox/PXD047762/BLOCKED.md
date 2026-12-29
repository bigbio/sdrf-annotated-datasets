# PXD047762: held in sandbox, the DIA SDRF failed two independent reviews

Makhmut et al., Mol Cell Proteomics 2024, doi:10.1016/j.mcpro.2024.100750 (PMC11067455).
Mouse FFPE liver, laser microdissection; 59 Bruker `.d` folders in three RAR archives
(49 diaPASEF, 10 ddaPASEF). The human tonsil runs of Figure 3 are not deposited as raw files.

## Files

| file | rows | review state |
|---|---|---|
| `PXD047762.sdrf.tsv` (DIA) | 49 | two FAIL rounds; the fixes made after round 2 are **not re-reviewed** |
| `PXD047762-dda.sdrf.tsv` (DDA) | 10 | **passed** review and is unchanged since; kept here because the dataset is incomplete without the DIA runs |

## DIA review history

Round 1, FAIL:

- Important: Figure 2B and Supplemental Figure S2B (`mmc2.docx`, not read at first) define
  preparation protocols 3, 4, 5 and 7 differently (15 rows). Fixed by recording an unresolved
  conflict and writing only what is not disputed.
- Minor, deferred: Lys-C on the one-step runs, omitted replicate columns, collision energy ramp
  not written.

Round 2, FAIL:

- Important: Lys-C was asserted for the six one-step Fig2A runs, but the sources for those runs
  name trypsin only.
- Minor: the protocol 3 conflict omitted the paper's Results text; the undisputed parts of
  protocols 3, 5 and 7 had been dropped; chromatography duration gave the method length
  (1260 s) instead of the observed span.

## Changed after round 2, not re-reviewed

- Six one-step rows: trypsin only; the second cleavage agent position is `not applicable`.
- Protocol 3, 5 and 7 labels now carry the parts on which both figures agree.
- The Results text is added to the protocol 3 conflict.
- Chromatography duration is the per-run span, 1258.8 to 1259.3 s.

`parse_sdrf` validation, `structure`, `convert-openms`, `rules`, the manifest checks and
`provenance check --require-reasons` pass on the changed file. `sdrf-tools reconcile` reports
`organism_contradicted`; both reviewers judged it a false positive.
`provenance check --require-review` is not expected to pass for the DIA file.

## Other open points

- `comment[chromatography duration]` in the DDA file still reads 1260 s (method length). It was
  not edited, because its approval is bound to the file's digest.
- `comment[file uri]` was inserted by a script after `sdrf-tools build`.
- DDA search settings are not deposited; DIA settings come from the paper only.

## What would unblock it

- A fresh independent review of the current DIA file, if a maintainer allows a third round.
- To replace the neutral protocol labels: a statement from the authors on whether Figure 2B or
  Supplemental Figure S2B defines protocols 3, 4, 5 and 7.
