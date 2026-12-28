# PXD075229: MMV022224 / TCMDC-135051 chemical pulldowns in Plasmodium falciparum

Reason: no-channel-map: 36 of 44 raw files are four TMT10plex experiments with no public channel-to-sample table. The other 8 label-free files are undocumented (replicates-unknown).

Unblock: the submitters supply the TMT channel-to-sample table for each of the four experiments, and explain the eight PfLink label-free files.

## Checked

- PRIDE record and file list (44 raw files, 4 mqpar files, 4 MaxQuant txt archives). No design or sample sheet is deposited.
- Paper (PMID 42345078, PMC13366577) and its supplement: describe single-concentration (100 uM competitor vs DMSO) and dose-response (10 nM to 100 uM) pulldowns with TMT, but no channel assignment. It refers to earlier work for TMT labelling.
- The cited method paper (PMC9469095): no channel layout for these experiments.
- mqpar files and, in each archive, summary.txt, parameters.txt and proteinGroups: TMT10 labels and fraction numbers only. Reporter columns are numbered 1-10 without sample names. Some channels carry almost no signal, but signal cannot establish which sample a channel holds.

## Deposit layout

| files | search | fractions | design |
|---|---|---|---|
| Pf2224-TMT-01..08 | txt_2224_pd (TMT10) | 8 | channel map unknown |
| VCL-Pf-2224-DR-01..08 | txt_2224_doseresponse, mqpar.xml (TMT10) | 8 | channel map unknown |
| GD-PD-T1..T10 | txt_tobin_pulldown, mqpar_tobin_pd.xml (TMT10) | 10 | channel map unknown |
| Tobin-Dr-01, -2, -03..-08, -9, -10 | txt_tobin_doseresponse, mqpar_tobin_dr.xml (TMT10) | 10 | channel map unknown |
| VCL-PfLink1/2-2224v2, -DMSOv2 | mqpar_2224_pd.xml (label free) | 1 each | experiments drug1, dmso1, drug2, dmso2 |
| pflink1-2224, Pflink1-DMSO, Pflink2-2224, Pflink2-DMSO | none deposited | 1 each | file names only |

The four searched label-free runs have a usable file-to-arm mapping. A curator could annotate them as a partial file, but that would cover none of the TMT experiments reported in the paper, so no SDRF was drafted.
