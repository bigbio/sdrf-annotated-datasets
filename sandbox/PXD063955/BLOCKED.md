# PXD063955

Status: BLOCKED. No SDRF built.

The deposit is TMT 18-plex (two plexes for proteome, plus phosphoproteome runs; BMDM and MEF cells, with and without imidazole propionate and AGN192403). The channel to sample map could not be established.

Sources checked:
- PRIDE record and file list: no design file.
- Paper (Europe PMC full text): states 18-plex TMT "as described"; no channel table.
- ProtTMTp1/ProtTMTp2 .msf StudyInformation: channels listed only as S1.. sample names, no sample group or factor. The analysis definition of ProtTMTp1 showed no channel-to-condition assignment. The PhospTMT .msf study tables likewise have no sample group or factor.
- Source data MOESM6 (Fig. 3): figure values only, no channel identities.
- Other supplementary files: Europe PMC archive download truncated or failed, static-content host returned HTTP 503. They remain unread.
- `sdrf-tools channel-evidence` did not run (helper script missing from the installed package).

To unblock: the authors' TMT channel layout for Tp1/Tp2 (proteome and phosphoproteome mixes), or a supplementary table that gives it.
