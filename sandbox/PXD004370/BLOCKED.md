# PXD004370 annotation blocked

PXD004370 (Stenotrophomonas maltophilia supernatant, iron-depleted vs normal LB, iTRAQ 4-plex; Virulence 2020, PMC6984648, DOI 10.1080/21505594.2020.1713649, PMID 31957553) deposits 8 raw `.d.zip` fractions (`1501173488F1`-`F8`, AB SCIEX TripleTOF 5600), 8 matching `.mgf` peak lists, one ProteinPilot `.group` file (`1501193488F1F8iTRAQ4-plex1.group`, 596 MB), one `Narcisse UPM iTRAQ.mzid` and `README.txt`. Only "plex1" is deposited, one of the two 4-plex runs.

The channel -> sample map is not available:
- **Paper:** says CS17 and LMG959, each in normal and iron-depleted LB, were analysed in "two biological replicas ... in a two 4-plex design" (4 conditions = 4 reporter channels per plex). No table gives which iTRAQ channel (114-117) carries which strain/condition, and which replicate the deposited plex is.
- **PRIDE record/FTP:** description names the two strains and conditions but no channel assignment; the README is only a file-mapping table.
- **Deposited search outputs:** the `.group` (ProteinPilot) and `.mzid` are 596 MB / 364 MB and were not opened (range reads are not possible from the cloud browser); ProteinPilot defaults would not label channels with sample names unless the submitter edited them.
- **Supplementary:** PMC reports no supplementary files (`hasSuppl: N`).

Also unresolved: which of the 4 conditions/2 replicates the single deposited plex represents, and the raw files are zipped Sciex `.wiff`-derived `.d` archives named only by run id.

**Evidence checked:** PX PROXI record, PRIDE FTP listing and README, Europe PMC record, PMC6984648 Methods.

**To unblock:** the iTRAQ 114-117 channel layout of plex 1 (from the authors, or from the sample labels inside the `.group`/`.mzid`).
