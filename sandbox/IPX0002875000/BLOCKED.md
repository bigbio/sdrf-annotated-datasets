# PXD024560 / IPX0002875000 - HDX-MS subproject BLOCKED (LiP-MS annotated separately)

**Project:** Discovery of a cooperative mode of inhibiting RIPK1 kinase (LiP-MS and HDX-MS of Nec-34/Nec-1s binding to RIPK1).
**Subprojects:** IPX0002875001 LiP-MS (9 runs, annotated in `datasets/IPX0002875000/`) and IPX0002875002 HDX-MS (47 runs, blocked here).

## What the HDX subproject contains
- 47 entries: `PK1-fullms_R{1,2,3}_{0,30,100,300,1000,3000,10000}s.raw` (free RIPK1), `PK1-N34-fullms_R{1,2,3}_{...}.raw` (Nec-34-bound RIPK1), fully deuterated and 0 s controls, plus an HDExaminer autosave file `PK1-N34-0909.autosave.hdx`.
- Protocol: LEAP PAL HDX system, deuterium exchange at 0-10000 s, pepsin column, LTQ Orbitrap Elite; HDExaminer 2.0 analysis of D-uptake per peptide.

## Why no SDRF is proposed
SDRF-Proteomics has no vocabulary for hydrogen/deuterium exchange experiments. There is no PRIDE acquisition term for HDX-MS (only DDA/DIA/PRM/SRM), and the deposited data are HDX D-uptake/rate tables rather than peptide-spectrum identifications from a database search. Writing rows with `comment[proteomics data acquisition method] = Data-dependent acquisition` or a label-free proteomics template would misdescribe the experiment, and the per-peptide time course is not a sample-level factor.

The LiP-MS subproject is a conventional DDA/MaxQuant experiment and is annotated separately.

## What would unblock it
An agreed SDRF extension for HDX-MS (acquisition term, exchange time semantics, per-state runs), or a decision to describe the HDX runs as raw files without attempting proteomics metadata.
