# PXD029866: BLOCKED

Reason: no-channel-map - no source states which TMT channel holds rotator cuff tendinopathy (RCT) or normal tendon; the replicate type of the channels is also unstated (replicates-unknown).

Unblock: The submitters provide a channel-to-sample table with pool composition (which of the nine patients) and replicate type for each of the six channels.

## Checked
- PRIDE record and complete file list: 4 raw fractions (HA119TPST_Fr1-4) and search_result.zip; no design file.
- Paper (PMC8886731) and its supplementary tables and figures: groups pooled "from the same group"; the western blot shows "3 duplicates" per group; no TMT channel assignment.
- MaxQuant output: parameters.txt, summary.txt and site and protein tables have numbered reporter columns only; no mqpar or experimental design.
- Raw fraction 1 (partial ranges): Q Exactive HF-X header; six strong reporters (126, 127N, 128C, 129N, 130C, 131).

## Candidate map (inferred from data, not used)
Channels 126, 127N, 128C = RCT and 129N, 130C, 131 = normal. Basis: the two channel sets separate cleanly, and this split best matches the published supplementary ratios. The match is imperfect (34 sites, median absolute log2 difference 0.038, 13 within 0.02; some sites differ by more than 2.5). It assumes reporter columns 1-6 follow ascending mass. It says nothing about what the three channels per group are. Useful as a question to put to the submitters.

## Facts for a later annotation
Human tendon; TMT 6 channels; 4 high-pH fractions; Fe-IMAC phosphopeptide enrichment; Q Exactive HF-X (PRIDE says HF); HCD 28 NCE; Trypsin/P, 2 missed cleavages in the search (paper says 4); Carbamidomethyl C fixed; Oxidation M, Acetyl protein N-term, Deamidation NQ, Phospho STY variable; 20 ppm FTMS fragment tolerance in parameters.txt.
No SDRF or provenance record was produced.
