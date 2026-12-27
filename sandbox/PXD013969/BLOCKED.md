# PXD013969: blocked (incomplete)

57 of 65 deposited runs are annotated. The eight protein-protein cross-linking quantification runs
(FOXO_DSS_1-4 and FOXO_DSG_1-4) are not.

## Reason

- The sample in these runs cannot be stated. Supplementary 1.4.1 (PMC6843354) describes free protein
  cross-linked with the d0 linker and DNA-bound protein with the d4 linker, mixed 1:1. The spectra do not
  match that: many species that are 1:1 d0/d4 doublets in the control runs (Foxo_*_HL_*) show one isotope
  form only in these runs.
- Their replicate structure is not established: the paper reports triplicates, four runs per linker are
  deposited, and only the file names number them.

## What would unblock it

The authors stating, per run, which protein state and which d0/d4 linker each of the eight runs contains
and which runs are replicates of one another.

## Partial files (partial/)

PXD013969-xlms-quant: run list with linker, instrument and acquisition facts only. It asserts no protein
state, isotope composition or replicate structure. It is not for submission.

## Other files in this folder

Four SDRF files that passed agent review, each with its evidence manifest and provenance record:
hdx (44 runs), peptide-mapping (3), xlms-identification (8) and dna-xlms (2). Minor findings remain open:

- hdx: the replicate numbers 1-4 come from file names; uptake agrees within each group, but whether they
  are exchange or injection replicates is unknown (the paper says triplicate).
- xlms-identification: no technical replicate column, so a structural check reports duplicate row
  coordinates; the 20 degrees C temperature is inferred; the Stavrox cleavage rule also cuts after Tyr.
- dna-xlms: two searched N-terminal platinum adducts are not listed for the trypsin-only run.
