# PXD009837 blocked

Reason: no-channel-map. The run PGT1-31..40 is an iTRAQ 8-plex mixture (SCX fractions), but no source read says which reporter channel carries which root sample. The paper (PMC9003149, section 4.4) names the 8-plex kit without tag assignments; its heatmap (Figure 3) names samples T1-1..3, T2-1..3, T3-1..3 (nine samples, two treatment contrasts) without channels or a split between PXD009837 and PXD009435; the supplement has no label table; the deposited Scaffold mzid names the mixture only 'iTRAQ Sample 1'. In the first 6 MB of the deposited MGF (1208 spectra), peaks at reporter m/z 113-119 occur in all spectra and m/z 121 in 6, which shows signal and not sample identity.

Unblock: Submitter provides a table of reporter channel to sample (genotype, temperature, replicate, any pool or reference) for the PGT1 mixture (and PGT2, PXD009435), and states how replicates T1-1..T3-3 relate to biological pools.
