# PXD064257 blocked

Reason: replicates-unknown - The supplement states that 34 healthy controls were analysed one or multiple times, 77 analyses in total, and the deposit holds HC1-HC77.raw.zip. No public source says which individual each HC file comes from, so source name and biological replicate cannot be assigned. The Waters headers give a sample description for only some HC files, as batch-local codes (e.g. C1, C2, Control 1) reused across batches.
Unblock: A table mapping every HC raw file to the healthy individual (1-34) and, if possible, that individual's age and sex.

Reason: contradicting-evidence - TFIID file numbers do not match the patient numbers of the paper. Supplemental table 2 assigns experiment 2 (two nuclear extracts) to patients #3 and #4, while the NE1/NE2 runs are named TFIID2 and TFIID3. It is therefore not established which individual each TFIID file comes from, across the Orbitrap, initial QTOF and confirmatory runs.
Unblock: A table mapping each TFIID raw file to patient #1-#6 of the paper.

Reason: no-sample-map - The deposit has no file-to-disease-group table for DC1-DC88 (DC45 is absent). Acquisition names in the headers give the group for only some files (IIM: DC1-5, DC12; Sjogren PSJS: DC13-18; SLE: DC25, DC53-60; SSc: DC83-88). Blocks DC1-12, 13-24, 25-60, 61-88 fit the published group sizes but that assignment is inferred for the other files.
Unblock: Submitter confirmation of the disease group of each DC file, and whether DC45 exists.

