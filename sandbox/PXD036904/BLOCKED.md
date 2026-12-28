# PXD036904, Synapt runs: BLOCKED (review failed)

Affinity-purified REX3-Pf332 fusion protein from P. falciparum, two gel samples, two HDMSE runs on a Synapt G2-Si (pA858D, pA858S). The three Orbitrap runs of the accession passed review and are in `datasets/PXD036904/PXD036904-orbitrap.sdrf.tsv`.

The draft SDRF is complete and passes `parse_sdrf validate-sdrf`. It is here because the independent review failed twice, the limit for this batch.

Open finding (both rows):
- `comment[precursor mass tolerance]` is `10 ppm`, as in the paper (S2 Text) and PRIDE. The search stored in the deposited Progenesis project (`MS21-007.ProgenesisQIPExperiment`) has 0.0681 Da, and three of its 266 matches are off by 10.6 to 11.0 ppm.

Minor: the scan window limits (m/z 50 to 2000) have no columns.

To unblock: set the tolerance to `0.0681 Da`, resolve the conflict in the evidence manifest, remove `blockers`, get a new independent review, and move the files to `datasets/`.
