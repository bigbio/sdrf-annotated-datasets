# PXD069785: BLOCKED

## Reason
1. The 15 TMTpro phosphopeptide runs (QexHF03_002967.mzML to QexHF03_002981.mzML, HILIC fractions 1-15, 12 reporter channels 126 to 132N) cannot be annotated: no source gives the channel to sample map.
2. `sdrf-tools rules` (and `reconcile`) raise a label blocker on the two label-free files, because the project record and mqpar.xml name TMTpro. The TMT labelling belongs to the phosphopeptide runs; the files were not changed to silence the check.

## Checked
- PRIDE record and file list; full text of PMC13054072.
- Supplementary Tables 1 and 2 (the article's only tables; Table 1 Info sheet maps the 12 DIA runs, Table 2 names channels only as reporter 1-12 of experiment "phos").
- Figure 1, graphical abstract, Supplementary Figures 1 and 2. Supplementary Figure 1H-I draws 12 TMT boxplots grouped by group colour; this plot order is not a stated channel map and was not used.
- Deposited mqpar.xml (TMTpro correction factors only, no sample or experiment design per channel).
- mzML headers (phospho runs carry only the sample id TMT_Phospho_f1..f15).
- No code or data repository is linked in the paper. `sdrf-tools channel-evidence` did not finish within the time limit, so its sources were gathered by hand.

## What would unblock
The authors' TMTpro channel to sample (group and replicate) table for the phosphoproteome plex. With it, a third file (PXD069785-phospho) can be built: 15 fractions x 12 channels, MaxQuant settings from mqpar.xml (Trypsin/P, 2 missed cleavages; Carbamidomethyl fixed; Oxidation, protein N-term acetyl, Phospho STY variable; TMTpro on K and N-term), HCD 33, Q Exactive HF. A reviewer or maintainer also needs to accept the label-free call for the DIA and library files.

## Partial files
PXD069785-dia.* (12 runs) and PXD069785-library.* (24 runs).
