# PXD067266 - blocked

Reason: no-sample-map. The study compares APE1 captured from HeLa under several conditions (untreated whole-cell lysate, nuclear extract, lysate after NIP particles, live-cell 1 h, live-cell 4 h, tBHP-treated lysate), but no source says which deposited raw file is which condition. Only 24315_ZRL0819_tBHP.raw names its condition (tBHP). The other eight run names carry an internal batch code and "APE1", "APE1_M1P", "APE1_1/_2" or "3_PO4".

Unblock: the submitter provides a table of raw file -> condition (lysate, nuclear extract, NIP, live cell 1 h, live cell 4 h, tBHP), which files are biological or technical replicates, and what M1P, PO4 and the _1/_2 suffixes mean.

## Checked
- PRIDE project record and file list (9 raw, 9 mzTab, per-run Excel tables; no SDRF, design or sample sheet).
- Article (PMC13069687) and its supplementary PDF: methods, figure legends, Figure 5f (PTMs by condition), supplementary MS/MS figures. One spectrum header names a raw file (23-322_ZRL1025_APE1-2, methyl K98), but the paper reports that modification for both live-cell time points.
- mzTab metadata and PSMs; the readable Excel tables (three returned HTTP 403: 23400_ZRL1218_APE1_2_ModifiedPeptides, 24315_ZRL0819_tBHP_ModifiedPeptides, 24427_ZRL1211_1_APE1_proteins).
- First 64 KB of each raw file: instrument, method path, original path and vial position; no sample description or condition.
- Matching the modification lists of each run against Figure 5f was not used to assign conditions: it would be an inference from results, several conditions share sites, and the deposited tables do not all correspond to the deposited mzTab search.

## Established (usable once the map arrives)
- Homo sapiens, HeLa; APE1 captured with bMIPAPE1, SDS-PAGE, in-gel trypsin digestion; label free; DDA.
- 23157_ZRL0607_APE1_M1P.raw was acquired on an Orbitrap Elite (CID, ion-trap MS2), not on the Orbitrap Fusion Lumos that PRIDE and the paper name. The other eight raw headers name the Fusion Lumos.
- Variable modifications differ per run (mzTab): 
  - 23157: Oxidation, Methyl, Succinyl, Phospho, SUMO2135, Acetyl, Met-loss, Met-loss+Acetyl; fixed Carbamidomethyl
  - 23322: Oxidation, Succinyl, Palmitoyl, Methyl, Acetyl, Met-loss, Met-loss+Acetyl; fixed Carbamidomethyl
  - 23400_1, 23400_2, 23414: Oxidation, Acetyl, GG, Nitrosyl, Met-loss, Met-loss+Acetyl; no fixed modification
  - 24315: Oxidation, Succinyl, Acetyl, Methyl, GG, Met-loss, Met-loss+Acetyl; fixed Carbamidomethyl
  - 24404: Oxidation, Phospho, Acetyl, Met-loss, Met-loss+Acetyl; fixed Carbamidomethyl
  - 24427_1, 24427_2: Oxidation, Acetyl, GG, Methyl, Phospho, Palmitoyl, Met-loss, Met-loss+Acetyl; fixed Carbamidomethyl
- The deposited search engine is Sequest HT in Proteome Discoverer; PRIDE and the paper name Mascot. PRIDE gives 0.5 Da fragment tolerance, the paper 0.02 Da.
