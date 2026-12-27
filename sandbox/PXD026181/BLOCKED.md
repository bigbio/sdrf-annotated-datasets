# PXD026181: BLOCKED

## Reasons
1. Replicate structure is not established. There are three pTINCR-HA IP runs and three control IP runs. No source read says whether runs 01-03 are independent immunoprecipitations (biological replicates) or repeat injections of one. The article reports only a fold change and t-test between "IP and control groups". The reporting summary's general statement (experiments repeated at least twice unless specified) does not describe these runs. Run suffixes are not evidence, so neither source names nor replicate numbers can be assigned.
2. The cell line used for the IP-MS is not stated. The interactome Methods and Results name no line. U2OS is named only for the co-IP validation. The PRIDE record gives organism part "lymph node", which the article does not confirm for this experiment. Without the line, organism part, disease, cell type and sex cannot be supported.

No SDRF, evidence manifest or provenance record was produced.

## What would unblock it
The submitting lab or corresponding author confirming:
- the cell line (and culture and doxycycline conditions) used for the HA immunoprecipitation;
- whether each of the six runs is a separate immunoprecipitation from a separate culture, and how control and pTINCR-HA samples pair;
- what the control was (uninduced, empty vector or untransduced).

## Established (reusable)
- Run groups: `DMNTR_Pos` is the pTINCR-HA IP and `Ctrl_Neg` is the control IP (PXD026181.run-groups.tsv). The article's source data and supplementary figures use "DMNTR" for the pTINCR condition; the reading of Pos/Neg as IP and control follows that alias and the Methods' "IP and control groups".
- Organism: Homo sapiens (PRIDE record; human database search).
- Technical values (PXD026181.technical.tsv):
  - Mascot result headers F003745.dat to F003750.dat (all six): trypsin, carbamidomethyl C fixed, oxidation M variable, 10 ppm, 0.8 Da, 2 missed cleavages, database label SP_Human_upep.
  - Raw headers (all six): LTQ Orbitrap Velos, data-dependent top 20, FTMS MS1, ion trap CID MS2 at 35 NCE, same 90 min LC method name, 110 min MS run time.
- Enrichment: anti-HA immunoprecipitation, HA peptide elution, trypsin digestion, label-free.

## Public evidence
- https://www.ebi.ac.uk/pride/archive/projects/PXD026181
- PMID 36369429, DOI 10.1038/s41467-022-34529-6, PMC9652315 (full text, Supplementary Information, reporting summary, peer review file, numeric source data)

## Limitations
- Duplicate and claim check (2026-12-27): no PXD026181 under datasets/ or sandbox/ on main; none of the open pull requests changed a file of this accession or named it; the only claim on issue #8722 naming it is the one for this annotation round. `sdrf-tools curated` itself failed (truncated GitHub listing).
- The source-data blot slides were not read.
