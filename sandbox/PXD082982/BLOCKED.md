Reason: no channel-to-sample map for the TMTpro channels; 4 of 16 signal-carrying channels are not described at all.
Unblock: submitter states the sample for each channel 126-134N (both sets), including 132C, 133N, 133C, 134N.

Checked:
- PRIDE record and file list (33 raw files: 20 whole-proteome fractions, 13 phosphopeptide fractions).
- Paper (PMC13892741) and supplement (Supplementary Methods S5, docx; xlsx sheet names and keyword search): TMTpro 16-plex, day-21 iNs, iaNs, caiNs, n=4 each; no channel layout.
- Both .msf files, read by HTTP range requests (study information and analysis definition): only default names "<file> - [tag]", no factors.
- Phosphoproteomics_metadata.csv / Full_Proteomics_metadata.csv: 12 columns WT_1-4, cAged_1-4, pAged_1-4; no channels.
- Reporter intensities for a PSM subset of the phospho .msf: signal in 126-134N; 134C and 135N empty. An approximate fit to the 12 columns gives 126-128N=WT, 128C-130N=cAged, 130C-132N=pAged. Not exact, so not used as a map.
- Not opened: the deposited Whole_Proteome.sdrf.tsv and Phosphoproteome.sdrf.tsv (annotation rule). A curator may wish to compare them with the above.

Search settings found (phospho .msf, for a later annotation): PD 3.0, SequestHT, trypsin (full), 2 missed cleavages, 20 ppm / 0.02 Da; fixed carbamidomethyl C, TMTpro K and peptide N-term; variable oxidation M, deamidation N/Q, phospho S/T/Y. Orbitrap Ascend.
