# PXD027628 - BLOCKED (no TMT channel-to-sample map, no file-to-tissue map)

## Established
- Mouse Ly6G+ neutrophils from lung and from bone marrow, control (UT) versus lung-irradiated (IR) BALB/c mice, 7 days after irradiation, n=3 mice per group (paper text and figure legends). Two separate TMT 6-channel sets, matching the Lung and Bone_Marrow experiments in proteinGroups.txt.
- 24 raw files. Run names in the raw headers (first 256 KiB of each):
  - A1-A6: Labelcheck_126 to Labelcheck_131 (Orbitrap Velos Pro). This gives the six reagents as 126-131; N/C variants are not stated.
  - A7-A8: TMT_mix_check (Q Exactive).
  - A9-A16: Fraction_01 to Fraction_08 (Orbitrap Fusion Lumos).
  - A17-A24: Fraction_08 down to Fraction_01 (Orbitrap Fusion Lumos, a different acquisition method).
- Search (paper and PRIDE record): MaxQuant 1.6.0.13, trypsin, 2 missed cleavages, carbamidomethyl C fixed, oxidation M and protein N-terminal acetyl variable.

## Not established
- Which TMT channel holds which condition and mouse, in either set.
- Which of the two fraction series (A9-A16, A17-A24) is lung and which is bone marrow. The headers inspected carry only run and method names and vial positions.

## Cross-check (a hypothesis, not a map)
Named granule-protein fold changes published for lung (Extended Data Fig. 3i) were compared with all 20 possible 3-versus-3 splits of the lung reporter columns (median-normalised log2). The best split has reporter indices 3, 4, 5 as irradiated (mean absolute log2 error 0.06; next best 0.12). No publication statement confirms it. For bone marrow no split stands out (best errors 0.38, 0.38, 0.40), as expected for near-identical proteomes.

## Sources checked
PRIDE record and file list; proteinGroups.txt (the only non-raw file in the list); paper full text; all 15 source-data workbooks (no channel or reporter terms); supplementary PDF (text layer: antibody and primer tables); Figure 2 and Extended Data Figure 3 images; raw header strings. No parameter file, experimental design or sample sheet is deposited. GEO series linked from the record are RNA sequencing according to the paper and were not opened.

## Other points for whoever unblocks this
- PRIDE lists the instrument as Q Exactive; the paper and the fraction raw headers say Orbitrap Fusion Lumos.
- The paper says 9 fractions; 8 fraction runs exist per series.
- The paper says a TMT 10-plex kit was used with 6 samples.
- Fraction_01 and Fraction_02 of series A9-A16 name a CID ion-trap method, unlike Fraction_03 onward; the paper describes HCD with Orbitrap MS2.

Reason: the channel-to-condition/mouse assignment of both TMT sets and the raw-file-to-tissue assignment are not stated in any source read, so SDRF rows cannot be written without guessing.

Unblock: the submitter supplies, for each TMT set, the channel-to-sample table (tissue, condition, mouse) and says which raw files (A9-A16, A17-A24) belong to which tissue, or deposits the MaxQuant parameter and experimental design files plus a sample sheet.

## Public evidence
- https://www.ebi.ac.uk/pride/archive/projects/PXD027628
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2021/12/PXD027628/
- https://doi.org/10.1038/s43018-022-00336-7 (PMID 35221334, PMC7612918)
