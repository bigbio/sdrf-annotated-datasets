# PXD039184 - BLOCKED (failed independent review)

HEK293T GFP-Trap immunoprecipitates, 21 raw files across seven conditions, drafted as one SDRF of 21 rows.

Reason: two independent reviews failed. Findings of the first round (collision energy, a missing variable modification, construct pairs) were repaired and verified. The second review found that the samples are GFP pull-downs, but the SDRF has no `characteristics[enrichment process]` or bait column, so it reads as whole-cell proteomes.

Unblock: a curator adds `characteristics[enrichment process]` with an immunoprecipitation value on all rows (optionally a bait column), revalidates, updates the manifest and has it reviewed again. Everything else was verified in the second review.

Smaller open points: the manifest's note on unavailable supplements is partly out of date, and its uncertainties list does not record that ORF = empty vector, TOR = Torin1 and the replicate numbering are inferred.

https://www.ebi.ac.uk/pride/archive/projects/PXD039184
