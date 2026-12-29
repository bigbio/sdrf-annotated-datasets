# PXD062440 - BLOCKED (partial draft available)

## Study
AP-MS of FLAG-tagged TRABD from mitochondria of SILAC-labelled HEK293 Flp-In T-REx cells versus control cells
(Q Exactive Plus, SDS-PAGE, MaxQuant 2.0.2.0). Companion deposits: PXD062418, PXD062420, PXD062441.

- PRIDE: https://www.ebi.ac.uk/pride/archive/projects/PXD062440
- Article: https://doi.org/10.1242/jcs.263576 (PMID 40105103)

## Reason
The deposit holds 36 raw files. Only 12 (QEplus036758-036772, search groups PR093 WT L1, L2, H1, H2) match the
described experiment. The other 24 (QEplus036720-036754, search groups PR092 WT, PR092 1hTAP and PR092 24hTAP, each
L1, L2, H1, H2) are not described in the PRIDE record: what "1hTAP" and "24hTAP" mean, which bait was purified and
which cells are in each SILAC channel cannot be established. In the deposited proteinGroups.txt their enrichment
pattern does not show TRABD as the bait, unlike PR093.

## Tried
- PRIDE record and file list; mqpar.xml, summary.txt, parameters.txt, proteinGroups.txt, msms.txt.
- Article: publisher returned HTTP 403; the Goettingen repository copy is behind a bot check (not bypassed); no full
  text or supplement in Europe PMC; no preprint found.
- PRIDE records of the companion deposits; a later open-access article citing the study (PMC13134618).

## What would unblock it
A statement from the article or the submitters on the PR092 files (bait, cells, the meaning of WT / 1hTAP / 24hTAP,
SILAC channel assignment), or confirmation that they do not belong to this dataset.

## Partial draft
PXD062440.sdrf.tsv (24 rows: 12 files x 2 SILAC channels) covers the PR093 TRABD experiment only. It passes
validation. The label-to-bait assignment is inferred from TRABD ratios in proteinGroups.txt.
It has not been independently reviewed.
