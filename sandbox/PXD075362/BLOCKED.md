# PXD075362: not ready for datasets/

Sample identity unresolved; the draft was withdrawn by its annotator after review.

## Latest review of PXD075362 (FAIL)
The SDRF asserts 20 biological samples; the paper states that each mouse heart powder was split between global and S-nitrosylation proteomics (5 + 5 mice). Acquisition values present in the raw files are omitted.

- **blocker** (source name and characteristics[biological replicate], all 20 rows): Each mouse was split between the two assays, so there are 10 biological samples, not 20. Give the global and S-nitrosylation rows of one mouse one source name if the Ctrl-n/MetS-n numbering can be confirmed as the animal identifier (both deposited searches use it; no source says so explicitly); otherwise the accession is blocked.
- **important** (missing comment[dissociation method], comment[collision energy], comment[isolation window width], comment[scan window lower limit], comment[scan window upper limit]): Add HCD, 26 NCE, isolation window width 2, scan window 380 to 980 after checking all 20 files.

## Annotator report
# PXD075362 - BLOCKED (after external review FAIL)
The review is right that the global and S-nitrosylation runs come from the same 10 mice: the paper says each pulverized ventricle was split into aliquots for global proteomics, metabolomics and S-nitrosylation proteomics. No source states that the number n in Ctrl-n/MetS-n (CTL-n/HFpEF-n) is the mouse identifier across assays, so shared source names are not written. The earlier 20-source draft is kept as PXD075362.sdrf.tsv.blocked and must not be contributed.

Evidence short of confirmation: supplementary tables mmc1 (proteome), mmc2 (metabolome) and mmc3 (S-nitrosylation) label samples CTL-1..5 and HFpEF-1..5 in all three; the run names in both deposited searches and raw headers are Ctrl-n/MetS-n, under different project codes.

Second obstacle: one SDRF cannot hold both assays under one source name, because (source name, biological replicate, technical replicate, fraction, label) must be unique; it would need two SDRF files or a curator rule.

Unblocks with: submitter confirmation of the numbering and a decision on the two-file layout.

Verified for later, in the raw method text of all 20 files (not applied to the draft): HCD, 26 NCE, isolation window 2 m/z, precursor range 380-980, fragment scan range 150-2000. Tolerance conflict (PRIDE 10 ppm, deposited settings Dynamic) should be recorded as unresolved.

