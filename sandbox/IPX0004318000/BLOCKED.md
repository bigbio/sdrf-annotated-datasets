# PXD033280 / IPX0004318000 - iTRAQ subprojects BLOCKED (PRM subproject annotated separately)

**Project:** The new landscape of differentially expression proteins in placenta tissues of gestational diabetes based on iTRAQ proteomics (PMID 36473392, doi:10.1016/j.placenta.2022.11.012; not open access).

The project has three subprojects:

| Subproject | Content | Status |
|---|---|---|
| IPX0004318001 | iTRAQ-Exp.1, 18 RAW fractions | BLOCKED |
| IPX0004318002 | iTRAQ-Exp.2, 18 RAW fractions | BLOCKED |
| IPX0004318003 | PRM verification, 10 RAW | annotated (`datasets/IPX0004318000/`) |

## Why the two iTRAQ subprojects are blocked
Subproject summaries: "Since there are 12 samples in total, this is the data of experiment 1/2" - iTRAQ-8plex screening of normal versus GDM maternal placentas. The RAW files are fractions (`iTRAQ-Exp.1_1.raw` ... `_18.raw`), not samples, and every channel-identity field is missing:

- The deposited MaxQuant outputs (`evidence.txt`, `parameters.txt`, `summary.txt`) name the runs `Z8321iQ01_1..18` and report reporter-ion MS2 quantification, but contain no channel-to-sample table.
- The deposit gives no iTRAQ label map (113-121 -> sample), no per-experiment sample list and no group assignment per channel.
- The paper is paywalled; its abstract confirms iTRAQ screening of GDM versus normal placentas but does not state which channel holds which sample, and the subproject summaries do not resolve the 12-sample split across the two 8-plex experiments.

An SDRF would need one row per channel per experiment with `comment[label]` (iTRAQ113 ... iTRAQ121) and the disease/replicate characteristics; assigning these would be a guess that determines every quantified ratio.

## What would unblock them
The iTRAQ 8-plex channel table for IPX0004318001 and IPX0004318002 (channel -> patient/sample, group normal vs GDM), and the mapping of the 12 samples onto the two experiments.
