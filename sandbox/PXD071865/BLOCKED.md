# PXD071865: BLOCKED

## Reason
The deposited runs do not match the sample description of the project.

- The PRIDE record describes germinal-vesicle oocytes from Mus musculus (wild type and Ogt conditional knockout).
- The deposited DIA-NN output shows human proteins. All of 200 randomly sampled leading protein accessions of report.pg_matrix.tsv are Homo sapiens (UniProt).
- Of 14133 distinct peptide sequences in report.pr_matrix.tsv, 4931 occur in the reviewed human proteome (with isoforms) and not in the reviewed mouse one; 9190 occur in both and 12 in neither (I and L treated as equal). Every one of the 12 searched runs has about 3200-4100 such peptides. The search used a human database, so this comparison cannot show mouse-only peptides, but a mouse sample searched against human sequences would not yield a third of its peptides as human-specific at 1% FDR.
- report.log.txt: database XC02406B1DA_combine.fasta (5057 proteins), not the Mus musculus FASTA (17191 entries) of the submitted protocol.
- Run names (WT, IP_375, IP_3194; the search also has IP_660, not deposited here) do not match the described WT versus knockout design. Nothing consulted defines 375, 660 or 3194, the human cell or tissue, or what "IP" was.

So organism, organism part, genotype, enrichment and replicate structure cannot be established for any of the 9 raw files.

## Evidence consulted
- PRIDE record and file list of PXD071865.
- Publication 10.1016/j.freeradbiomed.2026.02.054: abstract only (no open full text in Europe PMC). It mentions co-immunoprecipitation mass spectrometry identifying an OGT-NDUFA8 interaction, but gives no cell type for it. NDUFA8 (P51970) is not in the deposited protein matrix.
- DIA-NN_Results.zip: InputFiles.txt, report.log.txt, report.stats.tsv, report.pg_matrix.tsv, report.pr_matrix.tsv.
- XC02406B1DA_WT_1 raw folder: SampleInfo.xml, submethods.xml, diaSettings.diasqlite.
- Sibling project PXD071809 (same title and text; files wt1-3 and cko1-3), which appears to hold the oocyte proteome described.

Not checked: publisher full text and supplements.

## What would unblock it
A statement from the submitter (or the paper's methods) giving the species and source material of the XC02406B1 runs, the meaning of WT, IP_375, IP_660 and IP_3194, the immunoprecipitation antibody or bait, and the replicate design; or a corrected deposit.
