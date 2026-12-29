# PXD065182 BLOCKED

Reason: The deposit is incomplete and not run-resolved. FTSZ.rar is truncated, 25 of the 65 raw folders named by the deposited DynamX projects are not in the archives, and the runs that are present exist only inside four multi-run RAR archives, so comment[data file] cannot identify a run.
Unblock: The submitter re-uploads a complete FTSZ.rar, adds the missing raw folders (or says they are withheld) and deposits one archive per Waters .raw folder.

## Checked
- PRIDE record and file list: 4 RAR archives (CapRel, Complex, FTSZ, GP04), 13 peptide CSV files, 3 DynamX .DnX projects.
- Article full text (PMC13423816): HDX-MS methods and Fig. 5; it states triplicate labelling times but no run table.
- Member listings of all four archives, read from the RAR5 headers by HTTP range requests: 14 CapRel, 9 Complex, 5 FtsZ and 12 Gp0.4 raw folders (40 in total).
- DynamX projects (SQLite, tables RawFiles and States): state and exposure time (0, 1, 5, 15, 60 min) per raw file. All 40 archived folders are named there. See evidence/run_inventory.tsv.
- Not done: no archive was downloaded or extracted, and raw headers were not read. Article supplements were not searched.
- Points for whoever resumes: 250226_GP04_1min_2.raw appears twice in the Gp0.4 state of GP04.DnX; CapRel 15 min has both 250320_..._15min_2 and 250321_..._15min_2.

## Alternative considered
A four-row SDRF (one row per protein sample, data file = its archive) is technically possible, but it would drop labelling time and replicate and would point at a truncated file. A curator could choose it after FTSZ.rar is fixed.
