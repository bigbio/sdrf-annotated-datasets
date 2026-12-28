Reason: no-channel-map (also source-inaccessible, replicates-unknown). No readable source assigns the TMT channels of any plex to conditions.
Unblock: retry the Nature supplementary tables (Supplementary Tables 1 and 2) for the TMT1 and TMT2 channel maps; ask the authors for the TMT3 (Cdk1AS/AS, 3MB-PP1) assignment if no supplement gives it.

Checked:
- PRIDE record and file list: https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD025625 (42 raw, 42 mzIdentML; no sample sheet)
- Paper (author manuscript PMC9106935, doi:10.1038/s41586-022-04698-x): conditions, plate numbers and TMT reagents only
- Supplements: publisher HTTP 503; Europe PMC "not open access"; PMC returns a browser challenge page (not bypassed)
- Raw headers and mzIdentML: instruments, methods, modifications; no channel-to-sample information

Design from the paper:
- TMT1: 10-plex, Cdc7AID/AID;Tir1 ESC, vehicle vs auxin 24 h (5 plates each), 12 fractions
- TMT2: 11-plex, DMSO (3), auxin 5 h (3), 24 h (2), 48 h (3), phosphopeptides, 6 fractions, each run with CID and HCD MS2 (the unenriched part is not deposited)
- TMT3: 9 TMTpro channels, Cdk1AS/AS ESC, vehicle vs 3MB-PP1 24 h, proteome (12 fractions) and phospho (6 fractions, 3-CV and 2-CV FAIMS)

Drafts (PXD025625-TMT1, -TMT2, -TMT3-proteome, -TMT3-phospho): treatment, factor value and biological replicate are "not available"; source names are channel-neutral. parse_sdrf rejects them only for the unavailable biological replicate.
