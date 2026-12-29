# PXD025295 annotation report

Status: BLOCKED (no source for the run to sample map). No SDRF was built.

S-nitrosylated proteins of human umbilical vein endothelial cells (HUVEC), biotin-switch enrichment, treated with
mannitol + nLDL or with high glucose + oxLDL.

## What is known
- 4 raw files, CML-1-20170925 to CML-4-20170925; MaxQuant experiments e1 to e4 in the same order.
- LTQ Orbitrap Velos in all raw headers (the paper says TripleTOF 5600+), CID, ion trap MS2.
- The gel in Fig. 1a shows three samples: minus ascorbate (-Vc), mannitol + nLDL, high glucose + oxLDL.

## Sources exhausted
- PRIDE record and file list: no run list.
- Reporting summary (supplementary file 2) and the Fig. 2a spectrum: a CML-4 file name, no treatment.
- Paper (PMC8298471), supplementary PDF, source data workbook and blot slides: treatments are named, runs are not.
- Source data sheet "Fig. 1a": intensities per e1 to e4 without treatment labels. All 104 sites have no intensity in e1 and
  some in e4. That is a hint of a filter, not a map, and leaves e2 and e3 open.
- search.rar (summary, parameters, evidence, protein groups): only e1 to e4.
- Raw headers: vials E2 to E5, sample ID "F2" for all, no names or comments.

## What would unblock it
The treatment and replicate of CML-1, CML-2, CML-3 and CML-4, from the authors.
