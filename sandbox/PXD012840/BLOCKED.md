# PXD012840: blocked (not contributed)

Reason: characteristics[organism part] cannot be established. The samples are ribosome-enriched fractions of an Arabidopsis thaliana cell suspension culture, and no source read gives the tissue the culture was derived from. The corpus curation rule rejects `cell suspension culture` and `cell culture` as an organism part (sdrf-tools rules: BLOCKER, all 36 rows).

Unblock: the tissue of origin of this culture line (from the submitter, or the Methods of https://doi.org/10.1111/tpj.14713), or a maintainer decision on how plant suspension cultures of unstated origin are annotated.

## What is established (see PXD012840.partial.sdrf.tsv, 36 rows)

- Design: the FILE and COM fields of the deposited Mascot .dat files map each raw file to Un (untreated), H (H2O2) or M (menadione), T1/T3/T5 and R1-R4 (3 x 3 x 4).
- Treatments: 1 uM H2O2 and 5 uM menadione (abstract of PubMed 32027433).
- T1/T3/T5 read as days 1, 3 and 5 after transfer to 15N medium: this is the labelling schedule of the same group's untreated study (https://doi.org/10.1042/bcj20200385, dataset PXD012839).
- R1-R4 read as four biological replicates: inferred from the same study, which reports four biological replicates per time point and uses the same T/R naming. It is not stated for PXD012840 in any source read.
- Ecotype Landsberg erecta and growth medium: from the same companion study, not from the PXD012840 paper.
- Acquisition, from all 36 raw headers: Orbitrap Fusion, 60 min method, HCD 37%, ion trap MS2, MS1 350-1500 m/z, September 2017. The PRIDE record lists an Agilent 6520 Q-TOF instead.
- Search, from the .dat headers: trypsin, 1 missed cleavage, 50 ppm, 0.6 Da, variable Carbamidomethyl (C) and Oxidation (M).

## Sources not read

The publisher page and the institutional repository page of the dataset's paper both returned HTTP 403, as did a ResearchGate copy. No alternative route around these refusals was used.

## Checks on the partial file

parse_sdrf validate-sdrf (cached ontologies): passed with warnings. sdrf-tools structure: OK. sdrf-tools reconcile: 1 minor finding (the record does not name trypsin; the .dat headers do). sdrf-tools rules: organism-part BLOCKER. Comment on label: each run holds both 14N and newly made 15N protein; the file has one row per run labelled 15N.
