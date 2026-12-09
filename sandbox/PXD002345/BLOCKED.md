# PXD002345 annotation blocked

PXD002345 (ascending aorta of cholesterol-fed vs control male New Zealand White rabbits, 5 + 5 animals, Xu et al., Atherosclerosis 2015;242(1):268-276, PMID 26232167, DOI 10.1016/j.atherosclerosis.2015.07.001) is an 8-plex iTRAQ study on a QSTAR XL (SCX online fractionation, 10 salt steps). Twelve samples (10 individual aortas + 2 identical pooled reference samples) were split over two 2D LC-MS/MS runs, each sample in a different iTRAQ 8-plex channel.

The channel -> sample map is not available:
- **PRIDE record:** the sample/data processing protocols say the labelling was "randomized" so each run mixed both groups, but give no channel table, no animal-to-channel assignment and no run composition. The two reference channels are not located. Six samples per run in an 8-plex is also unexplained (two unused channels, or reference placement unknown).
- **Raw/deposited files** (PRIDE v3 `files/all`, 8 files, all PXD002345): three raw 7z bundles (`RabbitAortaiTRAQRun112Mar13.7z`, `RabbitAortaiTRAQRun213Mar13.7z`, `RabbitAortaiTRAQRun218Mar13.7z`; Run 2 apparently has two acquisition days), ProteinPilot result bundles/XML (`12Mar13RabbitAorta1.*`, `13-18Mar13RabbitAorta2.*`) and `RabbitNCBI.fasta`. Raw files are inside 7z archives (not range-readable here) and ProteinPilot output carries generic iTRAQ labels, not sample names. Per-run raw file names inside the 7z archives are therefore also unverified.
- **Paper:** closed (not in PMC; Europe PMC `isOpenAccess=N`, `inPMC=N`, no supplementary); ScienceDirect returned a Cloudflare captcha and doi.org was blocked, so the Methods/supplementary were not read.
- PRIDE FTP directory listing timed out (connection timeout); no submitter sample-metadata file is listed in `files/all`.

Search parameters are recoverable from the PRIDE protocol (ProteinPilot 4.0, trypsin, iodoacetamide, iTRAQ 8plex, rabbit NCBI subset), but with no channel identities no SDRF is emitted.

**Evidence checked:** ProteomeCentral PROXI record, PRIDE v3 project record and `files/all`, Europe PMC record for PMID 26232167, ScienceDirect (captcha). Raw files in `/home/claude/nz2/scratch/PXD002345/files.txt`.

**To unblock:** the paper's Methods/Table (iTRAQ channel per animal, reference channels, run composition) or the authors' sample sheet, plus the raw file names inside the three 7z bundles.
