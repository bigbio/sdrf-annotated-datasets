# PXD010769

Status: draft SDRF, not ready for `datasets/`. It passes `parse_sdrf validate-sdrf`, but did not pass independent
review.

Open finding of the latest review:

- `characteristics[treatment]` and `factor value[treatment]` of `Nsco_JN_TRADD_band5-8_20170127.raw`: all four runs
  say "transfection of Flag-hTRADD followed by infection with S. Typhimurium SL1344", but the Experimental Design
  table declares four groups. In the deposited search of these runs (`TRADD_transfection_Salmonella_infection`,
  `modificationSpecificPeptides.txt`) the R245A peptide `ALADPALDSLAYEYER` occurs only in experiments 3 and 4, and
  the R235A peptide `VGASLQR` only in 2 and 4. The review reads bands 5 to 8 as wild type, R235A, R245A and
  R235A/R245A, as for bands 1 to 4.
- Minor: the RAW264.7 rows name only the cell type "macrophage", while the HEK293T rows name the line.

The findings of the earlier reviews (organism of the recombinant-protein runs, MS2 analyzer of the mixed methods)
are fixed.

To unblock: check the two diagnostic peptides, set the construct of the four runs, and pass a new independent review.
Then remove `blockers` and move the folder to `datasets/`.
