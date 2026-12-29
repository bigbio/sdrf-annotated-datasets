# PXD003324 - BLOCKED (failed independent review)

"Multiplex selected reaction monitoring assay for quantification of 15 human tissue kallikreins in biological samples" (PRIDE; doi:10.1074/mcp.M115.057695). 29 Q Exactive Plus shotgun runs: 25 of recombinant kallikreins, 1 of heavy peptide standards, 3 of seminal plasma and sweat.

The draft SDRF passes `parse_sdrf` and the curation rules, but two independent reviews failed it.

## Open findings

1. Important: `characteristics[spiked compound]` of `SP_immunoMS_KLK4.raw` names only the heavy KLK4 peptide. The run also has MS2 spectra of the heavy peptides of the other 14 kallikreins, while the Methods describe one heavy peptide for this assay. An added mixture and carry-over from another run cannot be told apart.
2. Minor: reduction and alkylation of the same run are `not available`; PRIDE's general protocol and carbamidomethylated cysteine in the run speak for DTT and iodoacetamide.

## Needed to unblock

Either name the 15-peptide mixture and record the disagreement as a conflict, or write `not available` and give the evidence; then a new independent review. Everything else was confirmed by both reviewers.
