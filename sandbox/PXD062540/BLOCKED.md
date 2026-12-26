# PXD062540: not ready for datasets/

The text below is the annotating agent's report.

# PXD062540 (iTMTproC on a quadrupole-ion trap; TMTpro multiplexed) -- BLOCKED, no SDRF built
Reason: the channel-to-sample map cannot be established.
- 73 raw files, TMTpro multiplexed (yeast standard, yeast-human interference standard, Xenopus embryo time course in 24 fractions per method).
- Standards: the paper gives ratios 0:1:5:10:1:10:5:1:0 "across nine channels" but not the tag names of the nine channels.
- Xenopus: developmental stage per channel is shown only in Figure 4a (image not obtained); mzTab headers carry run names only, no sample or channel description.
Sources: PRIDE record and file list; full text and XML from the PMC open data bucket; mzTab header ranges (Ascend_XLA_IT, ORC_03662).
Not obtained: supplementary docx (NIHMS2104861) and figure images. Europe PMC supplementaryFiles returned HTTP 500; europepmc.org figure link returned HTTP 403 (not worked around); `sdrf-tools channel-evidence` failed on Europe PMC (HTTP 502).
Would unblock: Figure 4a / supplement or an author channel table with TMTpro tag per stage and per standard component.
