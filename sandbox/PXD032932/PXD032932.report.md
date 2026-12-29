# PXD032932: BLOCKED

Reason: no-channel-map. 6 of the 12 TMT channels in the deposit have no documented sample, and no file states the TMT tag of any channel.
Unblock: the submitter provides a table of raw file set, TMT tag and sample for all channels (including the two undocumented samples in each of TQ01, TQ02 and TQ03).

## Sources checked
- PRIDE record and file list (30 files: 27 raw, 3 MaxQuant txt archives; no design or mqpar file).
- Paper PMC9719669 and its supplement (Europe PMC). It describes six plasma pools (A1-A3, B1-B3; 10 donors each) in one TMT 6-plex, A1:126 to B3:131.
- Deposited parameters.txt, summary.txt and proteinGroups.txt of the three searches: each has 9 fractions and 4 reporter channels.
- Raw headers of one file per set: Orbitrap Fusion Lumos, method name containing TMT_6plex, HCD 32%.

## Finding
Supplementary table S1 ratios match reporter index 0 to A1/A2/A3 and index 2 to B1/B2/B3 in sets TQ01/TQ02/TQ03 (r 0.97-0.98).
Indices 1 and 3 are not accounted for by any source. The published single 6-plex layout does not fit the deposited data.
The instrument also differs: paper and PRIDE protocol say Q Exactive Plus, raw headers say Orbitrap Fusion Lumos.

Note: the evidence manifest has no "artifact" and an empty "claims" list, as specified for blocked datasets; the installed schema rejects that form.
