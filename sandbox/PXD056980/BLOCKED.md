# PXD056980: BLOCKED

Reason: no-channel-map. No public source says which TMT channel holds which condition (vehicle or staurosporine, vehicle or tunicamycin, replicate), which channels are unused, or which probe each group of raw files used.
Unblock: the submitter provides, for each of the eight run groups, the probe (P2-P6, R or S), the cell line, the TMT kit, and for every channel the treatment and biological replicate (or "empty"), and says how the 12 or 18 raw files of a group split into fraction sets.

## What is public

- PRIDE record and file list: 120 raw files and 8 Proteome Discoverer .msf files. Four groups are HEK293T with tunicamycin-related names (AJ12, RS3, RS6, cp78; 12 files each). Four are MDA-MB-231 or phosphorylation names (RS6, CP71, RS3, cp78; 18 files each). No sample sheet or design file.
- Paper (doi:10.1038/s41589-026-02216-y, PMC13787991): staurosporine for 3 h in MDA-MB-231, tunicamycin for 24 h in HEK293T, probes P2-P6, TMT 10plex or 16plex "across replicates". No channel table.
- Supplementary Tables 11 and 12 give SoL results per probe in columns DMSO-n, STR-n or Tuni-n, without TMT channel names and without raw file or run group names. Table 11 has 3 + 3 columns. Table 12 has 4 + 4 columns for P2 and 2 + 2 for the other probes. The Methods text states two biological replicates for SoL statistics.
- The run group names (AJ12, RS3, RS6, cp78, CP71) were not found as probe aliases in the Supplementary Information text.
- The StudyInformation table of six .msf files (read by HTTP range) lists a sample number (S1, S2, ...) per file and channel. Sample group and replicate group are empty. The extract is in PXD056980.msf-study-channels.tsv. It shows TMT 10plex for five of these files and TMTpro 16plex for the MDA RS3 file. The phosphorylation RS6 and CP71 .msf files have no StudyInformation table.

## Not inferred

The "3dmso3str" part of some file names suggests three vehicle and three staurosporine channels, but not which channels. No channel order, probe assignment or replicate number was inferred from names, column order or intensities.

## Limits of this search

The .pdStudy and .pdResult files are not deposited. The .msf processing parameters and the raw headers were not read, because neither would give the treatment per channel. A sibling dataset from the same paper (PXD056973) was not used as a source of channel assignments.
