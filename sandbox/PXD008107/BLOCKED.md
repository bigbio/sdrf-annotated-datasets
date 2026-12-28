# PXD008107

Reason: no-channel-map. The TMT10plex channel of each of the ten participants is not given in any public source read; the deposited .msf has only default channel sample names.

Unblock: a channel-to-participant table from the submitters (or a .pdResult with sample names). Possible second route, not completed: match per-channel reporter-ion abundances of the Plasmodium peptides in the deposited .msf to Table 8 of the paper (PMC5806893).

## Public sources checked
- PRIDE project record and file list (31 raw files, one 7.4 GB .msf; no design file)
- Paper full text, PMID 29425228 / PMC5806893 (Tables 1, 8; methods)
- BioStudies S-EPMC5806893 file list (two supplements: miRNA data and a protein list, per their captions; not opened)
- .msf, read in part by HTTP range: processing workflow and study definition

## Notes for a later annotation
- Participants: 5 KSHV+/HIV- (138-9, 146-6, 169-3, 361-0, 365-1), 5 KSHV+/HIV+ (025-1, 033-1, 037-2, 091-1, 174-5).
- 30 runs = 10 SCX fractions x 3 injections; the extra MO0930_TMT10_test run was also searched.
- Orbitrap Fusion (paper, PRIDE text; the PRIDE instrument field says LTQ Orbitrap), trypsin, HCD 40 NCE.
- .msf search settings: 10 ppm precursor, 0.02 Da fragment (paper says 0.6 Da); carbamidomethyl C fixed; variable oxidation M, TMT K, TMT peptide N-term, protein N-term acetyl (paper says N-term TMT fixed and carbamidomethyl variable).
