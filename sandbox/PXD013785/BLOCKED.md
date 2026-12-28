# PXD013785 blocked

Reason: no-sample-map. 12 of 72 runs (stems 3012_2, 3022_2, 3032_2, 3042_2; 3 injections each) cannot be assigned to a sample.
Unblock: the submitters supply the run-to-sample table, or the deposited searchfile.rar / article supplement become readable and state these four samples.

Checked:
- PRIDE record and file list: https://www.ebi.ac.uk/pride/archive/projects/PXD013785
- Deposited searchfile.rar: HTTP 403, not retried by another route.
- Article https://doi.org/10.1016/j.celrep.2019.10.082 (publisher PDF HTTP 403; not in PMC).
- Dataset S6 of PMC10483621 (a reanalysis of this deposit): assigns 20 sample stems to maturation stage and replicate 1-4; it does not list the four stems above.
- Raw headers (sample of files): same instrument and method; no sample description.

The draft SDRF covers all 72 runs; 60 are assigned, 12 carry reserved words. It does not pass validation:
biological replicate 'not available' is rejected, and 'sdrf-tools rules' flags organism part 'not available' on the same 12 rows.
