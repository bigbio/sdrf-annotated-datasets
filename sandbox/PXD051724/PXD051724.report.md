# PXD051724 - BLOCKED (no TMT channel map)

PXD051724 is a TMT study of Campylobacter jejuni NCTC 11168 grown under several conditions (deoxycholate, iron limitation, chicken exudate, mucin). It deposits 29 raw files in four fractionated sets: DOC/deferoxamine/exudate (5 fractions, 2018), 5CJvsMH (8 fractions, 2020), and MH/5% CJ/5% mucin "TMT9plex" Exp1 and Exp2 (8 fractions each, 2020).

Reason: no source says which reporter channel holds which condition or replicate. The Proteome Discoverer study definitions of three sets have default sample names ("... - [126]") and no factors; the 5CJvsMH set has no deposited pdResult. The paper and supplement cover only the exudate comparisons and give no channel assignment. They also state 6-plex TMT, whereas three sets use nine channels of a 10/11-plex.

Unblock: the submitter supplies, for each of the four sets, the condition and biological replicate of every channel (and which channels are unused), the reagent kit used, and how the sets relate to the published 5% and 100% exudate experiments.

Checked: PRIDE record and file list; full text (PMC11123243) and its supplement (Data S1-S3, supplementary tables and a keyword search of the figure legends); mzIdentML of all four searches; pdResult study definitions of Exp1, Exp2 and the DOC set (read by byte range); table list of the 5CJvsMH pdResultView; the earlier deoxycholate paper from the same group (PMC8015009), which deposits a different accession (PXD017934). Raw files were not opened, since headers do not carry sample-to-channel assignments.

https://www.ebi.ac.uk/pride/archive/projects/PXD051724
