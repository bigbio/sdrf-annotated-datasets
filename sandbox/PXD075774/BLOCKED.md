# PXD075774 BLOCKED

Reason: no-sample-map. Run-to-sample assignment cannot be established for the deposited raw files.
Unblock: the submitter provides a table mapping every raw file (1554: 4 runs, 1687: 11 runs, 1734: 4 runs) to sample, isotope label and medium.

Details:
- Study: Cupriavidus necator hydrolysate for 15N/13C labelling of EPHA2 kinase domain in Sf9 cells, Bruker impact II, MaxQuant 1.5.3.8 (paper PMID 41739268, PMC12935839).
- Deposited SDRF_Gande_et_al.xlsx lists Mass spec ID 1554 for two samples (II 13C, III 13C-15N) but 1554 has four runs (1325, 1328, 1330, 1332); MaxQuant summary names only the runs.
- 1734: table has 1734_02 and 1734_03; archive has 15N13C_1, _2, _3 and CTRL_4.
- 1687: _1, _2a, _2b, _3, _4, _5, _6 match table IDs by name; _7, CTRL_2710 and the 1687b runs have no table entry.
- Table IDs disagree with paper Table 2 numbering; paper IDs 1379-1387 are not deposited.
- PRIDE organism (Nosema spodopterae) is wrong; paper says Sf9 / Spodoptera frugiperda with human EPHA2 construct.
- Medium-based isotope labelling has no standard SDRF label encoding.
