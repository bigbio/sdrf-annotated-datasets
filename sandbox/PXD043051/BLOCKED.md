# PXD043051: blocked

Reason: the files of the 1 kGy time course (URBE-EN-200526-1 to -10, 20 files) cannot be mapped to time point or replicate from public evidence, and the deposit for sample 10 appears to duplicate sample 9 (raw folders about 30 KB).

Unblock: the submitter supplies a file-to-sample table (time point, biological replicate, injection), the true sample 10 raw data, and which of H1-H4 / X1-X4 are independent biological replicates.

## Findings

- 0.8 kGy (URBE-EN-200122-H1..H4, X1..X4, two injections each) maps to non-irradiated (H) and irradiated (X), 24 h. A partial SDRF with these 16 rows is included; it fails validation only because biological replicate is "not available" (the paper says duplicate, the search has four samples per group).
- 1 kGy: the search tables name samples CTL-A1..t72h-B2; no source links them to file numbers 1-10. Run or slot order is not used as evidence.
- t72h-B1/B2 peptide areas equal t72h-A1/A2 in all 391 rows. The 200526-10 peak lists match the 200526-9 ones in byte size (checksums differ; first 200 kB of 1579 and 1578 are identical).
- Spectral counts for UJR14855.1 (DNA ligase) are about 17-21 in files of samples 1-3 and 57-76 in samples 4-10, which does not fit a simple chronological order with two control and two t0h samples.
- The Reporting Summary gives two biological replicates and two injections for both doses, which matches 20 files at 1 kGy (5 time points x 2 x 2) but not their order.
- URBE-EN-200121-H10 (run 879) is in neither search.

## Checked

- https://www.ebi.ac.uk/pride/archive/projects/PXD043051 (record, file list, TableS1-S4, result CSVs, both mzid files)
- https://europepmc.org/articles/PMC10665377 (full text XML and the supplementary archive: Supplementary Information, Peer Review File, Reporting Summary, Source Data sheet names and strings; none gives a file-to-sample table)
