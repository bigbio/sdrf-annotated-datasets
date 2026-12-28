# PXD017787: BLOCKED

Reason: no public source gives the iTRAQ 8-plex channel-to-sample map. No reporter channel can be assigned to a condition or replicate for either the proteome or the secretome.
Unblock: the submitter provides, for every iTRAQ set (proteome iTRAQ1, iTRAQ2; secretome iTRAQ_1, iTRAQ_2), which reporter (113-121) carries which sample (C, I, L, IL and replicate number, plus any other or empty channels), and says what R1 and R2 are in the proteome file names. The methods section of the paper (doi:10.1016/j.molimm.2020.09.005) may give the same if someone with access reads it.

## What is known
- THP-1 derived macrophages, human; conditions control (C), DPP8/9 inhibitor 1G244 (I), LPS (L), 1G244 then LPS (IL) (Supplemental Table S2 legend).
- Table S2 has 12 proteome sample columns (C_1-C_3, I_1-I_3, L_2-L_4, IL_2-IL_4) but states no reporter mass or iTRAQ set for any of them. The column order is not evidence of a channel map.
- 46 raw files: proteome iTRAQ{1,2}_R{1,2}_S1-S6 (24), secretome iTRAQ_{1,2}_1-11 (22). Search output paths name the folders THP1_Proteome and secretome.
- Searches (Comet and X!Tandem): trypsin, 2 missed cleavages, carbamidomethyl C and iTRAQ8plex K / N-term fixed, oxidation M and iTRAQ8plex Y variable (X!Tandem also N-term acetyl and pyro-Glu/cyclisation). Raw headers: Velos Pro, HCD, 40 NCE.

## Public sources checked
- PRIDE project record and file list.
- Heads of deposited pep.xml files and of three raw files: no sample or channel names.
- Europe PMC: subscription article, no PMC copy.
- Publisher supplements mmc1.docx, mmc2.docx, mmc3.xlsx (Table S2): sample symbols, no channel map. Table S3 (secretome) was not found at the mmc4 names tried (404).
- Publisher article page: HTTP 403, not retried.
- Jagiellonian University repository record 264463: bibliographic description only, no full text.

## Possible other route (not attempted)
Re-extracting reporter intensities from the raw files and matching them to the normalised values in Table S2 might recover the proteome assignment. It would be a reconstruction, and would not cover the secretome.
