# PXD044327: BLOCKED

Reason: incomplete channel map (no-channel-map). The deposit is one TMTpro 18-plex pool (12 bRPLC proteome files and 12 SEC glycopeptide files); only 9 of the 18 channels can be tied to samples. Channels 127N, 128N, 129N, 130N, 131N, 132N, 133N, 134N and 135N carry full signal and no public source says what they hold.

Unblock: the submitter states the sample, genotype and treatment in each of 127N-134N and 135N.

## What is established

| Channel | Sample | Source |
|---|---|---|
| 126 | ALG1-CDG patient 3 | PMC7616334 Table S1 |
| 127C | ALG1-CDG patient 2 | PMC7616334 Table S1 |
| 128C | ALG1-CDG patient 1 | PMC7616334 Table S1 |
| 129C | PMM2-CDG P7 | PMC10454768 Supplementary table1 matched to pdResult abundances |
| 130C | PMM2-CDG P8 | same |
| 131C | PMM2-CDG P3 | same |
| 132C | control GM5400 | same (ALG1 Table S1: Control 3) |
| 133C | control GM5381 | same (ALG1 Table S1: Control 1) |
| 134C | control GM5757 | same (ALG1 Table S1: Control 2) |

Checks (over a subset of 600 proteins read from the pdResult): 32 proteins of the PMM2 table match the deposited scaled abundances within 0.05; 50 proteins of ALG1 Table S2 give the same fold changes within 0.002.

## Sources checked

- PRIDE record and file list for PXD044327.
- CDG_Fibro_TP.pdResult (partial range reads): study definition and StudyInformation (all 18 channels generic "Sample", no factors), TargetProteins abundances.
- CDG_Fibro_NGP.xlsx: glycopeptide identifications, no channel or sample columns.
- PMC10454768 (PMM2-CDG) and supplement; PMC7616334 (ALG1-CDG) and supplement; both use this run for 3 patients plus the same 3 controls.
- PMC11166087 (GLM101 treatment) and supplement: its data are a separate deposit, PXD050018, with different raw files; it does not give a channel map for this run.
- PMC7617596 (SRD5A3-CDG) supplement: a different cohort, no link to these channels.

## Notes for a later annotation

- The raw files were renamed on deposit; the pdResult lists 051222_RB_PMM2-CDG_Glycomine_Fibro_Round2_TP_Fr1..12.raw (acquired May 2023, Orbitrap Eclipse).
- The glycoproteomics search output labels the tag "TMT16plex" (same mass as TMTpro).
