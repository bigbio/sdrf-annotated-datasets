# PXD077768 - BLOCKED (12 of 18 TMT channels carry samples that no public source identifies)

Reason: no-channel-map. The deposited Key.xlsx maps six channels only (4A, 4B, 4C = 131N, 131C, 132N; 5A, 5B, 5C = 132C, 133N, 133C, with "131" read as 131N), but the runs carry reporter signal from real samples in all 18 TMTpro channels.

Unblock: the submitter supplies the sample (vORF or control, and replicate) loaded in 126, 127N, 127C, 128N, 128C, 129N, 129C, 130N, 130C, 134N, 134C and 135N, and states what "4" and "5" are and which cells are the control.

## Established
- Study: whole-cell proteomics of A375 cells (CVCL_0132) expressing viral ORFs, seeded in triplicate (Cell 2026, PMID 42392077, DOI 10.1016/j.cell.2026.05.024). The paper reports only the MC162R comparison from this deposit (Figure S5F, Table S6).
- Files: 14 raw files (sa01107 to sa01118, sa01113a, sa01113b), 14 mzIdentML files and Key.xlsx. Key.xlsx says all raw files are HPLC fractions. The paper says twelve non-adjacent superfractions were analysed; how sa01113, sa01113a and sa01113b relate was not established.
- Instrument (sa01107 raw header): Orbitrap Ascend. Acquisition: DDA with FAIMS, HCD (paper).
- Search (mzIdentML of sa01107 and sa01113, Comet): TMTpro +304.207145 on K and peptide N-term (static), carbamidomethyl C (static), oxidation M (the only variable modification), precursor 50 ppm, fragment_bin_tol 0.02 (the record's protocol states a product ion tolerance of 0.03 Da). Digest: Lys-C then trypsin (paper).

## Channel check (one fraction, sa01107; curator re-analysis, not a submitter statement)
- Reporter ions of identified spectra show signal of similar size in all 18 channels (4.8 to 6.3 percent of the total each).
- The channels group by correlation into six sets of three: 126/127N/127C, 128N/128C/129N, 129C/130N/130C, 131N/131C/132N, 132C/133N/133C, 134N/134C/135N.
- log2(group 5 / group 4) correlates with the Table S6 log2 fold change (r = 0.72, 4113 proteins), higher than any other ordered pair of those six sets. This indicates that group 5 is MC162R and group 4 its comparator. It is an inference from the data.
- The other 12 channels cannot be assigned to any vORF from these data or from the sources read.

## Conflict
The Figure S5F legend calls the comparator "wild type A375 cells"; the Methods say A375-pINDUCER20-BFP cells were transduced with vORFs.

## Sources checked
PRIDE record and file list; Key.xlsx; article full text; supplementary PDF and Tables S1 to S8; mzIdentML search settings; sibling records PXD077896 and PXD077910 (other experiment types, no TMT key). No code or data repository for this deposit is cited (Data availability: other data on request).

## Public evidence
- https://www.ebi.ac.uk/pride/archive/projects/PXD077768
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2026/09/PXD077768/Key.xlsx
- https://europepmc.org/articles/PMC13429030
