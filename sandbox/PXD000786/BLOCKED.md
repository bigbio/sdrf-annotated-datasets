# PXD000786: BLOCKED

Reason: no-channel-map. No source states which iTRAQ reporter tag (114-117) holds the BMP-1 sample and which the E94A sample in any of the three experiments. Figure 1c says only "label 1" and "label 2"; Table S1 gives E94A and BMP1 intensities without masses. The deposited peak lists do not settle even the tag pair (summed reporter signal: Exp1 116 and 117; Exp2-SPE and Exp3-SPE mainly 116; Exp2 and Exp3 ultrafiltration mainly 114). The deposited peak lists for Exp2 and Exp3 also disagree with the two-channel intensities in Table S1.

Unblock: the submitters state, per experiment and concentration method, the two reporter tags and which holds BMP-1 and which E94A. A curator alternative is to convert the .wiff files and match reporter intensities to the E94A/BMP1 columns of Table S1.

## What is established
- Human HT1080 conditioned medium, BMP-1 versus inactive E94A; three experiments (Exp1: SPE; Exp2 and Exp3: SPE and ultrafiltration), five duplex pools.
- All 105 .wiff runs are assigned to experiment, method, OFFGEL fraction and m/z window in PXD000786.run_map.tsv (from the deposited result titles). Counts: Exp1-SPE 23, Exp2-SPE 21, Exp2-Ultra 21, Exp3-SPE 18, Exp3-Ultra 22.
- QSTAR XL; trypsin, 1 missed cleavage; 0.4 Da precursor and fragment tolerance; variable modifications in the results: iTRAQ4plex, methylthio (C), oxidation, acetyl, deamidation.

## What was checked
- PRIDE record and complete file list; all 105 result XML files; all 105 generated peak lists (reporter ions); the mzTab header of two runs.
- Article page (through a page-reading tool) and Figure 1; Supplementary material 1-4 (from BioStudies S-EPMC11113849).
- Not read: the .wiff files. Not used: pages behind refusals or bot checks (listed under "unavailable" in the evidence manifest).

No SDRF or provenance record was produced: every row would need a channel label that no source gives.
