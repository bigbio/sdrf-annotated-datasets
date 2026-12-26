# PXD059060: not ready for datasets/

The text below is the annotating agent's report.

# PXD059060: BLOCKED (no SDRF built)

Fiskus et al., HemaSphere 2026, doi 10.1002/hem3.70289 (PMC12806299). FHD-286 in AML194 and UCSD-AML1 cells.

Reason: the TMT channel-to-sample map cannot be established.
- The deposit holds 25 raw files (53219_1_ECL_1068_hs_TMT10_MS2_plex2, F01-F25) and their 25 pepXML files. No design or annotation file.
- The paper and supporting information (s001-s004) give no channel assignment.
- The descriptions also disagree with the files: PRIDE says TMT16plex and 24 peptide pools; the file names say TMT10 and the
  pepXML search uses TMT10/11 tags (+229.163, MSFragger 3.8); PRIDE says Orbitrap Eclipse, the supplement says Exploris 480
  and names MOLM13 (TMT10) and DF16835 (TMTpro) cells, which are not these samples.
- It is therefore not confirmed that the deposited files are the AML194/UCSD-AML1 experiment at all.

To unblock: the submitter's channel map for this plex and confirmation of which samples the files hold.
