# PXD009695: BLOCKED

Reason: no-sample-map. The three archives (fatbody.larva/pupa/adult.raw.rar) give the developmental stage, but no source read says what the individual RAW files inside them are. Listed names follow zhongL_10_1-style (zhongL_10_2, zhongL_11_1, zhongL_11_2; zhongP_5_1, zhongP_5_2, zhongP_6_1); biological replicate, gel fraction and repeat injection cannot be assigned from these suffixes. Strain, sex, exact day and pooling are not stated either.

Unblock: a submitter table (or the methods of the study that first generated these spectra) mapping each RAW file to stage, biological sample, gel fraction and replicate.

## Checked
- PRIDE record and file list (3 RAR archives, 3 Mascot .dat files): https://www.ebi.ac.uk/pride/archive/projects/PXD009695
- Mascot headers (first 64 KB) of ZB10.dat, ZB10-bombyx.dat, ZB10-Drosophila.dat: merged ZB10.mgf peak list; Trypsin, PFA=1, 20 ppm, fragment 0.1 Da, Carbamidomethyl (C) fixed, variable Gln->pyro-Glu (N-term Q), Oxidation (M), Deamidated (NQ). No run-to-sample information in these headers. The record states 0.6 Da and protein N-terminal acetylation instead; which search applies to these runs was not settled. The rest of the .dat files (3.5-4.2 GB each) was not read.
- RAR file headers by range request: partial listing for larva and pupa (connection reset after the first three entries). The adult archive request returned HTTP 403 and was not retried.
- Paper (PMID 31250652, https://doi.org/10.1021/acs.jproteome.8b00965): abstract only (not open access, not in Europe PMC). Supplement not read.
- A Europe PMC search for an earlier silkworm fat body proteome study by this group found none that accounts for these files.

## Note
The record describes a collection of spectra generated earlier in the laboratory (same series as PXD009671, a re-deposit of PXD006655). Whether these fat body runs are also a re-deposit was not established.
