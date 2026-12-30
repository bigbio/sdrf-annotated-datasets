# PXD015378 - blocked

Reason: no-channel-map. The deposit quantifies 8 TMT channels (127N, 127C, 128N, 128C, 129N, 129C, 130N, 130C), but no source read says which channel holds which sample (biotin-UFM1 control or E2~dID, and which replicate).

Unblock: the submitters (Mansfeld lab; Choudhary lab) supply the channel-to-sample table for the TMT set, or a supplementary table (for example Table S2) with reporter columns that name both channel and sample.

## Established
- 24 raw files: one TMT set, fractions P01-P12, each with a second injection on a shorter gradient (suffix R; PRIDE sample processing protocol).
- Deposited Proteome Discoverer result (JoergF_UFM1_8plex_V2A-2.2.0.388.pdResult): quantification method JoergM_UFM1TMT8plex_RG234622 with the 8 channels above; study factors empty; samples named only "Fusion_Joerg#F_UFM1_8plex_P0 - [channel]", all of sample type "Sample".
- Preprint (doi:10.1101/2020.02.03.931196): E2~dID on extracts of asynchronously growing RPE-1 cells, biotin-UFM1 as control, TMT10plex labelling, on-bead trypsin digestion. Its methods text matches the PRIDE protocols. It names hTERT RPE-1 (CVCL_4388) among the cultured lines.
- Preprint Figure S4A is a PCA with points labelled Control 2, 3, 4 and E2~dID 2, 3, 4; the legends speak of three independent experiments. The figure gives no channel names, and no source read accounts for the other two of the 8 channels.
- The conventional order (first four channels control, last four E2~dID) is not stated anywhere and was not used. Reporter intensities were not used to assign conditions.

## Sources tried
- PRIDE project record and file list; no publication is linked.
- bioRxiv preprint, full-text page and PDF. Its supplementary-material page listed no files, so Table S2 was not obtained.
- Europe PMC searches (title, authors, accession): only the preprint; no journal version found. The bioRxiv details API gives "published": "NA".
- pdResult: the input file, analysis definition and consensus workflow tables, read by HTTP range requests. The .msf and the result tables were not read.
- BioStudies, Zenodo and figshare searches, and two web searches (journal version, dissertation): nothing with the channel map.
- sdrf-tools channel-evidence: only the project record as a source.
