Reason: no-channel-map. The TMT10 channel to sample (NTP concentration, SDS vehicle control, ATP-depletion condition) assignment is not stated in any source that could be read.
Unblock: the submitter provides the TMT channel table for each of the 12 experiments (S0774-S0776, S0843-S0845, S0874-S0876, S0991-S0993), or a retry reads the article's Supplementary Data and finds that they name the channels.

Checked:
- PRIDE record and file list (144 raw files = 12 experiments x 12 fractions, 144 Mascot .dat files): no design or sample sheet is deposited.
- Full text of PMID 30858367, including Methods and figure legends, and the images of Figures 3 and 4: each SPP TMT10 experiment holds nine NP40 samples (vehicle and 0.1, 0.5, 1, 2, 4, 5, 8, 10 mM ligand) and one SDS vehicle; the in-cell experiment holds control, D1 and D2, each NP40 and SDS. No channel labels are given.
- Header of one Mascot result file (F064479.dat): search settings only, no sample or channel names.
- Not read: the article's supplementary files. Europe PMC supplementaryFiles returned HTTP 429 and then 500, the publisher returned 503, and PMC served a "Preparing to download" page instead of the files (not bypassed). `sdrf-tools channel-evidence` timed out.
- The paper links https://git.embl.de/kurzawa/sw2dTPP for the 2D-TPP analysis code (not fetched; it is described for 2D-TPP, not for these SPP runs).

No channel order was assumed from laboratory convention.
