# PXD048618: blocked (failed-review)

Phosphoproteomics of the meiotic divisions of budding yeast (PMC10987667), 187 raw files in three SDRFs: `tmt10` (145
files), `tmt16` (24) and `ip` (18). All three validate, and every run and annotated channel has a sourced sample.

Known: files, channel maps (from the authors' analysis scripts), samples, replicates and acquisition settings held up in
the reviews. `ip` passed its review.

Missing: the variable modifications of the MaxQuant 1.6.17.0 searches (24 files of `tmt10`, all of `tmt16`). The Methods do
not name protein N-terminal acetylation, but the results speak for it. `tmt10` failed three review rounds and `tmt16` two
of three, so neither can be published now. Also undecided: these runs carry signal in channels that no source describes;
the SDRFs have no row for them.

**To unblock:** `mqpar.xml` or `summary.txt` of these searches, or a curator's decision on the modification list and on the
undescribed channels, then one more independent review. `ip` can be promoted alone.
