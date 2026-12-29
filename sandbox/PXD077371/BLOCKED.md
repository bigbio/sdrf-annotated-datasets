# PXD077371

Reason: no-channel-map. The C2C12 qXL-MS runs are four TMTpro 16-plex pools (2 x 2 design: palmitate-induced insulin resistance or control, with or without insulin, n=4), and no public source says which channel holds which sample.

Unblock: the submitter provides the channel-to-sample table for each of the four TMTpro experiments (F1-F4), including which 16 of the TMTpro channels were used.

Checked:
- PRIDE record and file list (132 raw files and pLink2Results.zip): https://www.ebi.ac.uk/pride/archive/projects/PXD077371
- Paper full text: https://europepmc.org/articles/PMC13538405
- Appendix, Dataset EV3-EV5 and figure source data (Europe PMC open-access copy and BioStudies S-SCDT-10_1038-S44320-026-00224-7); Table 1 of the paper lists reporter masses only
- pLink2Results.zip (read by HTTP range): file listing and parameter files; no reporter quantification or sample sheet seen
- Sample_IDs.xlsx of PXD075147 covers the DIA PCP-MS runs only

Established, for reuse (PXD077371.run-map.tsv): raw file to TMTpro experiment, SEC fraction and RP fraction. Instrument per the paper: Orbitrap Eclipse, DDA, HCD 35 +/- 8 %. Search per pLink2 parameters: trypsin, 2 missed cleavages, 20 ppm precursor and fragment, carbamidomethyl C and TMTpro N-term fixed, oxidation M and TMTpro K variable, linker PhoX (tBu-PhoX reagent). Raw headers were not read.

Not resolved: parameter file titles or spectrum lists disagree with their folders for F1_SEC4 and F3_SEC5.
