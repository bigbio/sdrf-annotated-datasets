# PXD045801 - BLOCKED (no run-to-sample map)

Dataset: "A YTHDF-PABP axis is required for m6A-mediated organogenesis in plants" (PRIDE, Arabidopsis thaliana seedlings, IP-MS, label-free DDA, Q Exactive). 36 raw files and 5 search files. Publication: PMID 38009565, PMC10702811, DOI 10.15252/embr.202357741.

Reason: the raw file names carry only dates and running numbers, and no source that could be read says which run is which bait, variant or mock purification.
Unblock: the authors (or the paper supplementary tables, if their column headers name the runs) give the run to sample table, including the replicate and experiment each run belongs to.

## What is established
- Groups in the article text: ECT2-mCherry wild type and deletion variants (RFP-Trap), HA-ECT2 (anti-HA), ECT3-Venus (GFP-Trap), ECT1-FLAG-TFP (anti-FLAG M2), and mock purifications from non-transgenic plants; three replicates each; 9 to 10 day old seedlings.
- Trypsin and Lys-C digestion, 2-chloroacetamide alkylation.
- 36 deposited runs in five acquisition batches: 6 (2019-06, numbers 23-25 and 32-34), 6 (2019-11, 01-06), 6 (2020-03, 8-13), 6 (2020-09, 40-45), 12 (2022-06, S20-S31).
- The five Proteome Discoverer .msf files were partly read over HTTP range requests (input file table and workflow settings). They list the runs, including runs that were not deposited, but the fields read hold no sample names.
- Search settings from those workflows: Trypsin, 2 missed cleavages, 10 ppm precursor, 0.02 Da fragment, static Carbamidomethyl (C). Variable modifications differ between the five searches: N-terminal acetylation in all; Oxidation (M) in all except the 2019-11 search; Deamidation (N, Q) in the 2019-06, 2019-11 and 2020-03 searches; Met-loss and Met-loss+Acetyl in the 2020-03, 2020-09 and 2022 searches. Database Araport11, except the 2019-11 search (Swiss-Prot Arabidopsis).

## Why blocked
- PRIDE gives no run to sample table, and the article text read does not name any raw file.
- The article supplementary files were not obtained: the Europe PMC supplementaryFiles service returned HTTP 500, the PMC file links returned a web page instead of the file, and the publisher pages returned HTTP 503.
- Batch size and run order do not say which batch is which experiment. Guessing from identified bait peptides would be an inference about sample identity, and was not attempted.

No SDRF or provenance record was produced. Public evidence: https://www.ebi.ac.uk/pride/archive/projects/PXD045801 and https://pmc.ncbi.nlm.nih.gov/articles/PMC10702811/
