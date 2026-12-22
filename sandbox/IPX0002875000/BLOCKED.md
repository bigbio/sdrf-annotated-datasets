# PXD024560 / IPX0002875000 - HDX-MS subproject BLOCKED (LiP-MS annotated separately)

**Project:** Discovery of a cooperative mode of inhibiting RIPK1 kinase (LiP-MS and HDX-MS of Nec-34/Nec-1s binding to RIPK1).
**Subprojects:** IPX0002875001 LiP-MS (9 runs, annotated in `datasets/`) and IPX0002875002 HDX-MS (blocked here).

## What the HDX subproject contains
- 47 deposited entries, of which **43 are RAW files**: `PK1-fullms_R{1,2,3}_{0,30,100,300,1000,3000,10000}s.raw` (free RIPK1), `PK1-N34-fullms_R{1,2,3}_{...}.raw` (Nec-34-bound RIPK1), fully deuterated and 0 s controls; plus an HDExaminer autosave file `PK1-N34-0909.autosave.hdx` and three HDX rate/difference CSVs.
- Protocol: LEAP PAL HDX system, deuterium exchange at 0-10000 s, pepsin column, LTQ Orbitrap Elite; HDExaminer 2.0 analysis of D-uptake per peptide.

## Why no SDRF is proposed
PRIDE has no hydrogen/deuterium-exchange acquisition term under PRIDE:0000659 (only DDA/DIA/PRM/SRM), and the deposited non-RAW outputs are HDX D-uptake/rate tables rather than peptide-spectrum identifications from a database search. Writing these rows with `comment[proteomics data acquisition method] = Data-dependent acquisition` and a label-free proteomics template would misdescribe the experiment: the measured quantity is per-peptide deuterium uptake across an exchange time course, not peptide abundance.

`characteristics[sampling time]` exists and could carry the exchange times, but there is still no compliant acquisition term or identification data type for HDX-MS, so the file cannot be represented as a valid proteomics SDRF.

## What would unblock it
An agreed SDRF extension for HDX-MS (acquisition term, per-state/time-point semantics), or a decision to deposit/describe the HDX runs without attempting proteomics metadata.
