# PXD054169: VPS39 interactome in ASFV-infected and uninfected porcine WSL cells (AP-MS)

Reason: no public source assigns the 15 deposited runs to biological replicates.
Unblock: the submitters state the biological replicate of each deposited run.

## What was checked

- PRIDE project record and file list: 15 .zip archives named by bait, infection tag and a number 1-4 (GFP uninfected only 1-3); no sample sheet.
- Paper (PMC11437485): four independent biological replicates, with no run-to-replicate map. Supplementary Table S1 holds protein tables only.
- MaxQuant mqpar.xml and proteinGroups.txt: experiment names repeat the run names.

The draft SDRF has all other sample and run metadata; characteristics[biological replicate] is 'not available',
which parse_sdrf rejects. The run-name numbers were not used as replicate numbers.
