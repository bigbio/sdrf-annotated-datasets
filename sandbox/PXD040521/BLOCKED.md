# PXD040521 blocked

Reason: replicate structure cannot be established. The three runs of each condition (named Mock_1..3 and PRV_1..3) could be separate samples or repeated injections of one sample, and the public sources do not settle it.
Unblock: submitter states, for both sets (RE288LPSc succinyl-enriched and RE288LQ proteome), whether runs 1-3 of each condition are independent cultures and preparations (biological replicates) or injections of one preparation or pool (technical replicates).

## Why
- The publication for the proteome set says "mock group and the PRV group, each with three duplicates". It does not say "biological".
- The acquisition SampleInfo.xml of the six succinyl runs gives the IDs RE288LPSc_MOCK_1..3 and PRV_1..3, but all three Mock runs were injected from autosampler position Slot1:41 and all three PRV runs from Slot1:42 (runs about 105 minutes apart, 4 ul each).
- The six proteome file names show the same pattern (Mock_1..3 all Slot1-32, PRV_1..3 all Slot1-33). Their SampleInfo.xml was not read.
- Within-group agreement is very high (proteome LFQ: Pearson r 0.992-0.996 on log2 values; succinyl-site intensity: r 0.982-0.993). This is compatible with reinjection but does not prove it.
- One vial position per group speaks against three separate samples. The per-run sample IDs and the paper's wording speak for them. Run suffixes and vial positions alone do not establish replicate numbers.

## What was established
- Organism and cells: Sus scrofa PK-15 (porcine kidney), infected with pseudorabies virus (strain RA, MOI 1, 36 h in the proteome paper) or mock-infected.
- Files: 12 Bruker .d.zip runs. RE288LPSc_* (6) are the anti-succinyllysine enrichment, searched in combined.zip with variable Succi (K). RE288LQ_* (6) are the label-free proteome, searched in txt.zip. They would be two separate SDRF files.
- Run to condition: given by the file names and the search-output experiment names.
- Search settings (both MaxQuant 1.6.15.0): Trypsin/P; fixed Carbamidomethyl (C); variable Oxidation (M), Acetyl (Protein N-term), plus Succi (K) in the enriched set; TOF MS/MS tolerance 20 ppm. Precursor tolerance is not reported in parameters.txt.
- Instrument: PRIDE lists timsTOF Pro 2; the paper says timsTOF Pro; the acquisition method is named "for acylation_Pro2.m".
- The full text of the succinylation letter (PMID 36975827) could not be read.

## Public evidence
- https://www.ebi.ac.uk/pride/archive/projects/PXD040521
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2023/03/PXD040521/
- PMID 40391135 (PMC12085936), proteome paper
- PMID 36975827 (PMC10134788), succinylation letter
