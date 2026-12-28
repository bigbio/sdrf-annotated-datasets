Reason: no-channel-map. PXD019165 is one TMTpro multiplex (experiment wp-esf_160, 24 fraction files) and no public source read assigns its channels to samples.
Unblock: the submitters supply the channel-to-sample table of wp-esf_160, including the DMSO channels and the use of any remaining channels.

Checked:
- PRIDE record and file list (24 raw files, one pep.xml, no sample table): https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD019165
- Paper (PMID 33275901, PMC10294644): experiment identifier and general method only.
- Table S1: https://ars.els-cdn.com/content/image/1-s2.0-S0092867420314458-mmc3.xlsx. wp160 is MOLT-4 treated with DB0646 or SK-3-91 at 1 uM for 1, 2, 4, 8 and 12 h, one replicate each; no channels.
- Other supplements (mmc4-mmc10, Data S1): screened, no channel assignment found.
- pep.xml header (and sampled start and end): quantification method name only (TMTpro_UL295799).
- Header of esf_00076a.raw: Orbitrap Eclipse, run name wp-esf_160; no sample names.

For a later annotation:
- Search settings in the pep.xml (Proteome Discoverer 2.4, SequestHT): trypsin, 2 missed cleavages, precursor 10 ppm, fragment 0.2 Da; fixed TMTpro (K, peptide N-term) and carbamidomethyl (C); variable oxidation (M), phospho (S, T, Y), protein N-terminal acetyl, Met-loss and Met-loss+acetyl.
- The same file's workflow header lists 20 ppm and 0.5 Da for the regression settings, and the PRIDE text gives 20 ppm and 0.6 Da without phospho.
- samples.tsv lists the 10 treated samples; the DMSO samples are left out because their number in this experiment is not stated.
