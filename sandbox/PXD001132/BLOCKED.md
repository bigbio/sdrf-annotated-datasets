# PXD001132: BLOCKED

Reason: replicates-unknown. The run-level structure of the 30 chloroform-methanol runs (levels 1/2 and A-D) is not documented, and the replicate and run counts contradict the paper.
Unblock: a per-run table (material, biological replicate, technical replicate, fraction) for the 35 wiff files, from the submitter or from the first author's thesis (https://ses.library.usyd.edu.au/handle/2123/10189).

## What is established
- 35 wiff files, each with one mzIdentML result. Glycine max root nodule symbiosome membrane, QSTAR Elite, trypsin.
- Scaffold sample paths in the mzIdentML files: A1, A2, B1-B3 = "Experiment 1 Stripped"; J, K, L, M runs = "Experiment 4 C:M".
- J-M match the four C:M biological replicates of the paper (inferred).

## What is not
- Meaning of 1/2 (J1 vs J2 and so on) and of A-D. The paper says three technical replicates; the deposit has 3-4 runs per group.
- Stripped SM: three biological replicates in the paper, two sample folders (2 and 3 runs) in the deposit.
- Paper vs mzIdentML: Carbamidomethyl vs Carboxymethyl (methods also state MMTS alkylation); 0.2 Da vs 0.1 Da.
- J1A.wiff is 131072 bytes with a 30-minute method, unlike the other runs.

## Sources checked
PRIDE record and file list; PMC article text; all 35 mzIdentML files; all 35 wiff headers; web search for the thesis (found, but the repository returned a bot check). Europe PMC full text and supplement APIs do not serve the article; the supplement PDF was not retrieved.
