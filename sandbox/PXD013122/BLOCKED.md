# PXD013122

Reason: no-channel-map. TMT6 (3 PTPN2 KO and 3 WT mouse OT-I CD8 T-cell samples), but no source assigns any reporter channel to a genotype or mouse.
Unblock: submitter states genotype and mouse replicate for each of channels 126, 127, 128, 129, 130, 131.

Checked:
- PRIDE record and file list (three 7z archives: Phosphoprotome.7z, WholeProteome.7z, MQSearchResult.7z; no sample sheet).
- Paper full text (PMC7408006) and supplementary PDFs mmc1 and mmc2: labelling is described, no channel table. No code or external data repository is cited.
- MQSearchResult.7z: experimentalDesignTemplate.txt, txt/parameters.txt, txt/summary.txt, proteinGroups.txt header. Reporter columns are numbered 0 to 5 only; experiment is "PhosphataseKO".
- sdrf-tools channel-evidence did not complete (two www.ebi.ac.uk read timeouts).
- Channel genotype was deliberately not inferred from quantitative values.

Notes for a later annotator (from the deposited design template and summary):
- Phosphoproteome: 12 raw files (02815_B*), 6 fractions x 2 injections; whole proteome: 32 raw files (02846_G*). Raw files are inside the 7z archives, whose contents were not listed.
- Design template and summary give 02846_GG1_..._R07 fraction 2, although the name suggests 7; confirm with the submitter.
