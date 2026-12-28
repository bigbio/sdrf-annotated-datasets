# PXD010110: blocked (DIA files only fail one curation rule)

Reason: spec-limitation. `sdrf-tools rules` raises a `label` blocker on PXD010110-nurd-DIA and PXD010110-subcomplex-DIA. The samples are label free; the heavy Arg/Lys labels belong to the spiked AQUA standards, which the targeted-proteomics template records in `comment[modification parameters]`.
Unblock: a rule exemption for spiked-standard labels, or a curator decision to leave UNIMOD:267 and UNIMOD:259 out of the two DIA SDRFs (other AQUA annotations in the corpus do this), then rebuild and re-check.

The two DDA SDRFs pass all checks. The sample-to-file mapping is complete for all 98 raw files.
