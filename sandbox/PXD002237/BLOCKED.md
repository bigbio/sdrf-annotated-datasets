# PXD002237 - BLOCKED: no iTRAQ 8-plex channel-to-sample map

## Reason
The study compares S. cerevisiae QA23, S. uvarum CECT 12600 and S. kudriavzevii CR85 grown at 12 and 28 C in
chemostats (D = 0.04 h-1), with two culture replicates per condition, labelled with iTRAQ 8-plex in two
experiments. No source found states which reporter (113-119, 121) carries which culture in either experiment.

## What is established
- Experiment A: runs JMG_i1_IEF.1-11.wiff (peak list JMG_iTRAQ_2013.mgf, searched in ScvsSk.mzid.gz).
- Experiment B: runs jmg_141023_i.1-11.wiff (peak list jmg_141023_i.1_MGFPeaklist.mgf, searched in ScvsSu.mzid.gz).
- Both mzid files (Mascot 2.4.1) list reporters 113, 114, 115, 116, 117, 118, 119, 121 with number-only sample names;
  precursor 50 ppm, fragment 0.6 Da, trypsin, fixed Carbamidomethyl (C) and iTRAQ8plex (N-term, K),
  variable Deamidated (N, Q), Oxidation (M), iTRAQ8plex (Y).
- Instrument TripleTOF 5600. 11 files per experiment, although the methods say the IPG strip was cut into 15 pieces.
- The deposit description says ProteinPilot/Paragon; the deposited search files are Mascot.

## Sources checked
- PRIDE record, file list and folder listing: no sample sheet or label table.
- Both mzid files: no sample description beyond the reporter number.
- Paper (doi 10.1016/j.jprot.2016.06.023, PMID 27343759): abstract only. The open submitted manuscript at
  digital.csic.es (handle 10261/138127) returned 500/502/504 errors on repeated attempts. Europe PMC has no full text.
- Publisher supplements: mmc1.xlsx (per-culture protein ratios, columns named by species, temperature and replicate,
  no reporter numbers); mmc2.pdf (conflict-of-interest form).
- Thesis of E. Garcia Rios, Universitat de Valencia, 2016 (roderic.uv.es handle 10550/56208), chapter 4: same design
  and methods, no label assignment.

## Attempted reconstruction (not used)
Protein reporter ratios were recomputed from the deposited peak lists for all 56 channel pairs and compared with the
mmc1.xlsx columns. No assignment was unambiguous: several S. cerevisiae and S. kudriavzevii columns correlate moderately
with pairs over 113 (r about 0.6-0.8), different columns share the same best pair, and the S. uvarum columns match no
pair (r near 0). The table is also internally inconsistent:
- sheet "Sk12 vs Sk28": "Sk 12 1" and "Sk 12 2" are identical for all 126 genes;
- sheet "Sc12 vs Su12": the "Sb 12" columns equal the "Sb 28" columns of sheet "Su12 vs Su28" for 35 of 40 shared genes;
- sheet "Sc12 vs Su12" names "Sc 12_2.3" and "Sc 12_2.4", which the described two-replicate design does not explain.
The quantification here (no isotope correction, Mascot identifications) differs from the authors', so the comparison is
approximate.

## What would unblock
The submitter's labelling table for both experiments: reporter -> species, temperature and culture replicate, including
whether any culture was labelled twice or shared between experiments. The manuscript at digital.csic.es should also
be read once the server responds, though the thesis version of the same methods gives no label assignment.
