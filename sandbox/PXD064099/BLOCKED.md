# PXD064099: BLOCKED

## Reason

1. **Disease group per sample cannot be established.** The publication compares plasma from early-stage
   breast cancer and benign disease (n = 6 each). The deposit holds 12 sample codes (S006, S009, S012,
   S013, S014, S015, S016, S019, S025, S028, S029, S033), each run as `Lipase_O` and `Lipase_X`
   (24 raw files). Nothing retrieved says which code is cancer and which is benign. The file names,
   PRIDE record, DIA-NN logs and protein matrices carry no group. Assigning groups would be invention.
2. **The design of the 36 optimization runs (20250206_*) is not documented in what was retrieved.**
   The starting plasma (pool or individual) and the meaning of C1-C3 (biological, preparation or
   injection replicates) are not stated, so source names and replicates cannot be assigned.
3. **Duplicate deposited files.** For each of C1, C2 and C3, `Lipase_37`, `Lipase_3U` and `Lipase_1h`
   have the same byte size, and four sampled 1 MiB blocks (start, one third, middle, end) have
   identical SHA-256. These appear to be three acquisitions deposited as nine files (one shared
   37 C / 3 U / 1 h condition used in the temperature, concentration and time comparisons).
   Full-file hashes were not completed for all nine.

## Evidence checked

- PRIDE project record and file list: https://www.ebi.ac.uk/pride/archive/projects/PXD064099
- Deposited DIA-NN logs and protein matrices (conc, temp, time, order, lipase)
- Article abstract and front matter (PubMed 42609020, https://doi.org/10.1002/jms.70104)
- Article full text and supplement: not retrieved. Europe PMC full-text and supplementary endpoints
  returned server errors (HTTP 500), the Europe PMC PDF view and the publisher page returned 403,
  the PMC page asked for a browser check, the NCBI efetch XML omits the body, and the NCBI BioC
  service returned no result. figshare search by DOI returned nothing.

## What would unblock it

- The article (PMC13482137) Methods, tables and supplementary files, if they map S-codes to
  cancer / benign, or such a table from the authors.
- A statement of the plasma used in the optimization experiments and what C1-C3 are.
- Confirmation from the submitters (or full checksums) that the 37 / 3U / 1h files are the same runs.
