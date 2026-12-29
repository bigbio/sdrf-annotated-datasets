# PXD012691 - BLOCKED

Reason: the biological sample of at least two deposited runs is contradicted between the authors' labels and the instrument's own acquisition records (H2_1_mod.raw, CWT2_1.d), with a weaker doubt for CAR2_rep2.d. Each of the first two is the only run for the second biological replicate of its group, so replicate numbers cannot be assigned without guessing.

Unblock: the submitter states which pooled cortex sample was injected in H2_1_mod.raw, CWT2_1.d and CAR2_rep2.d.

## Contradictions

| deposited run | authors' label | acquisition record | vial |
|---|---|---|---|
| H2_1_mod.raw | H2, run 1 (1 ppm, recovery) | acquired as H1_3.raw, 2018-09-21 | C3 (H1_1/H1_2: C7; W1: C3) |
| CWT2_1.d (WT.zip) | CWT2, run 1 (control, treatment) | acquired as CWT1_Rep3.d, sample name CWT1 | P1-E3, same as CWT1_1 and CWT1_2 |
| CAR2_rep2.d (1ppm.zip) | CAR2, run 2 (1 ppm, treatment) | acquired as CAR2_rep2_CAR1.d, sample name CAR2 | P1-E1, the CAR1 vial (CAR2_rep1: P1-E2) |

## What is otherwise established

- Mus musculus C57BL/6NTac, cerebral cortex, sodium arsenite 0, 0.1 or 1 ppm for one month, with or without 10 days of recovery. Each biological replicate is a pool of 3 cortices; SNOTRAP enrichment, trypsin, label free.
- Q Exactive runs (.raw): treatment 0.1 ppm LC1_1, LC1_2, LC2_1, LC2_2; recovery control W1_1, W1_2, W2_1, W2_2; recovery 0.1 ppm L1_1, L1_2, L2_1, L2_2; recovery 1 ppm H1_1, H1_2, H2_1_mod.
- Agilent 6550 runs (.d): treatment control CWT1_1, CWT1_2, CWT2_1 (WT.zip); treatment 1 ppm CAR1_rep1-3, CAR2_rep1-2 (1ppm.zip).
- Search (paper 4.17): Spectrum Mill, SwissProt mouse, 20 ppm precursor, 50 ppm fragment; carbamidomethyl C fixed; Met oxidation, protein N-terminal acetyl, Asn deamidation variable. Raw headers and acquisition methods were not checked for tolerances or scan ranges.

## Other points to settle when unblocked

- The Agilent .d names are inside ZIP files and are not themselves entries of the PRIDE file list.
- Paper 4.15 says "replicates from each group were pooled and used for analysis"; confirm that the biological replicates were not physically mixed.

## Checked

- PRIDE record: https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD012691
- Paper (PMID 32486366): https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7312481/fullTextXML
- Supplement: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7312481/supplementaryFiles
- Deposited result workbooks, ZIP central directories and Agilent sample_info/worklist files, Thermo raw headers (range reads): https://ftp.pride.ebi.ac.uk/pride/data/archive/2021/09/PXD012691/
