# PXD071094 - BLOCKED

Reason: No source states which treatment the "A" runs received (no-sample-map), and the replicate structure is not stated (replicates-unknown).

Unblock: The submitter states which runs are A23187-treated, what the Con runs received, and whether runs _1 to _3 are independent biological samples or repeat injections.

Details
- Runs: A_1-3 and Con_1-3. The PRIDE record says C. parvum was stimulated with 3 uM A23187 at 37 C for 30 min and the supernatant analysed; it never uses the label "A" and describes no control group. "Con" names a control; "A" = A23187 would rest on an initial letter and elimination.
- Checked: PRIDE record and file list, DIA-NN log and InputFiles.txt, analysis.tdf metadata of run A_1 (SampleName XB00409DA_A_1, Description empty), Europe PMC search (no publication for this dataset found). PMC12604037, from the same group, is a TMT secretome study with a different accession (PXD028969).
- PXD071094.sdrf.tsv is a draft: treatment is "control" on Con rows and "not available" on A rows; replicate columns are omitted. It passes validation with one offline ontology warning.
