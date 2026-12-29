# PXD038502 - BLOCKED

Reason: no channel map for 6 of 20 runs. PAQMAN (4 runs, TMT10): the channel to oligo-concentration assignment is not stated. YY1 DNA pulldown (2 runs, dimethyl label swap): which label carries which oligo in the F and R runs is not stated.
Unblock: submitter (or the published paper/supplement) provides the TMT channel to concentration table and the nuclear extract source for PAQMAN, and the light/medium to oligo assignment for the F and R pulldown runs.

## What was checked
- PRIDE record and file list (20 raw files, 6 zips).
- PD_BBC3.zip, PD_KLF3.zip: protein table headers and oligo sheets. Only one of the two replicate runs per oligo has a PD table. No concentrations.
- MaxQuant_Yy1.zip: mqpar.xml (DimethLys0/Nter0 and DimethLys4/Nter4; experiments F, R), summary, oligo sheet (CG_YY1, AA_YY1).
- bioRxiv preprint full text (10.1101/2022.04.04.486948): pulldown used F121 nuclear extract with Cast and 129Sv oligos, duplicates with label swap; no assignment; no PAQMAN.
- Published paper (10.1038/s41587-023-01715-w): not read. Europe PMC has the abstract only; publisher supplement URLs (guessed file names) returned 503; the Radboud repository copy (hdl 2066/296485) returned 403. Not worked around. A person opening that copy and its supplement may resolve the blockers.
- Nature Protocols follow-up (10.1038/s41596-024-01026-7): not read (repository copy returned 403).

## Not blocked (no SDRF drafted, stopped at triage)
14 label-free runs: MCF7 cells and nuclei (2, HFX) and nuclear proteomes of MCF7, F121, R1 and NPC in 3 replicates each (12, Exploris 480).
The three MaxQuant result zips for these were not read.
