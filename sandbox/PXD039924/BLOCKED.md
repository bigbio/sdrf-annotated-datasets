# PXD039924 - BLOCKED (TMT analysis has no channel map)

EN450 covalent molecular glue degrader study in human HAP1 cells: a TMT 6plex proteome analysis (8 fractions) and an isoTOP-ABPP analysis (20 raw files).

Reason: no source read assigns TMT126-TMT131 to the three DMSO and three EN450 samples of the TMT analysis (Table S3 labels the columns only control 1-3 and EN450 1-3, and the deposit has no TMT design or result file), so the accession can only be covered in part.

Unblock: the submitter states the reporter ion of each of the six TMT samples.

The isoTOP-ABPP part is drafted here (`PXD039924-isotop.sdrf.tsv`, 40 rows) and has NOT been independently reviewed. It needs that review before promotion. Its light/heavy labels were written by a script after `sdrf-tools build`, and `parse_sdrf convert-openms` rejects those label terms.

Checked: PRIDE record and file list, raw-file headers, article PMC10121878 and publisher supplements, deposited isoTOP.csv.

https://www.ebi.ac.uk/pride/archive/projects/PXD039924
