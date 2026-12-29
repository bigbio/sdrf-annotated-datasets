# PXD071598: held (curation-rule blocker that needs a maintainer decision)

## Reason

`sdrf-tools rules` exits 1 with one BLOCKER (label): every row says `label free sample`, while the PRIDE record
states TMT labelling. Dataset annotations in this round require `rules` without a blocker, and the tool offers no
waiver, so the file is held here although it passed independent review.

## Why the finding appears wrong for these rows

- The article's supplement says TMTPro labelled the 12 ABM and Creative Bioarray samples, not the ScienCell
  cholangiocytes, whose peptides were kept separate.
- The 12 deposited raw files are the ScienCell diaPASEF runs, with one quantity column per file in the search report.
- The TMT DDA arm named in the project-wide PRIDE record has no raw files in the deposit.

The independent reviewer reached the same judgement and kept `label free sample`.

## What would unblock it

A maintainer accepting the rule finding as a false positive, or a change to the rule or PRIDE record. Then move
the SDRF, evidence manifest and provenance record to `datasets/PXD071598/`.

## Other points

- The authors call the triplicate wells technical replicates although they were treated and digested separately;
  the SDRF follows the authors (one source name per dose).
- Donor, lot, age, sex, ancestry and health status are not reported.
