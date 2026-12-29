# PXD014362 blocked

Reason: no-channel-map. The TMT6plex runs 20190124_fb_sdea_sidj_ms2.raw, 20190403_FB_sdeamod_tmt_lysc.raw and 20190420_FB_sdeA_sidJ_invitro_TMT.raw have no public channel-to-sample assignment.
Unblock: the submitter provides condition and replicate per TMT reporter channel for each of the three runs.

## Checked
- PRIDE project record and file list (73 raw files, 9 MaxQuant archives).
- Paper (PMC6715450, Nature, doi 10.1038/s41586-019-1440-8): text and legends.
- Europe PMC supplementary files: Supplementary Information PDF and guide; no channel table.
- summary.txt and parameters.txt of all 9 MaxQuant archives (read by HTTP range; the result tables were not downloaded).
- Not checked: publisher source-data files (the publisher link answered 503 to automated requests).

## Notes for a later annotator
The other 70 raw files are label-free and belong to separate analyses whose file names and MaxQuant experiment labels look usable:
SidJ interactome (GFP-SidJ IP vs mock, 3 replicates x 5 fractions, 30 files); in vitro time course (0/5/15/30/60/120 min x 3, 18 files);
glutamylation IP from infected cells (NI, WT, dSidJ, dSidE x 3, 12 files); Legionella-purified SidJ gel fractions (6 files);
in vitro +/- ATP (2 files); SdeA with/without SidJ, LysC (2 files).
They were not annotated because the dataset cannot be completed.
