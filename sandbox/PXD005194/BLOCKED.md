Reason: No TMT10 channel-to-sample map: nine samples (mock, petroleum coke, urban particulate; triplicates) are not assigned to reporter channels in any source read.
Unblock: Obtain the channel-to-sample table for both TMT sets (A549 and EpiAirway), from the authors or the facility, or from supplementary tables S2/S3 downloaded by a person if they carry per-sample channel columns.

Details: The PRIDE record, its file list, the author manuscript (PMC6853184) and both deposited MaxQuant archives (parameters and result tables; reporter columns are numbered 0-9 only) give no channel assignment. Reporter signal is near zero in column index 8 for the A549 set and index 9 for the AIR606 (EpiAirway) set, so the two sets do not appear to use the same nine channels; signal cannot assign groups. Supplements S1-S4 could not be retrieved (bot check, publisher 403, not in the open-access subset); they may or may not contain the map.

Other points for whoever resumes:
- Two separate TMT10 sets and MaxQuant analyses (A549: 17 deposited raw files; AIR606: 26), so two SDRF files are appropriate.
- The A549 search output also lists Secr-020304, which is not deposited. Output raw names Secr-NN correspond to deposit names A549-NN.
- Deposited parameters: MaxQuant 1.5.2.8, fixed carbamidomethyl (C), 20 ppm FTMS / 0.5 Da ITMS, CID ion-trap MS2 (msms.txt).
- The record's disease field (pulmonary fibrosis) does not describe the samples: A549 is an adenocarcinoma line; EpiAirway cultures are primary cells.
