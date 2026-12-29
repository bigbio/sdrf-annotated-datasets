# PXD003113

Status: draft SDRF, not ready for `datasets/`. It passes `parse_sdrf validate-sdrf`, but failed two independent
reviews.

Open findings of the second review:

- `comment[chromatography duration]`, all rows: the column holds the observed retention-time span of a run. The
  values are the planned run times of the instrument methods.
- The six AQUA runs: each eluate was divided into three parts with different spike amounts, and the paper calls them
  n = 3 technical replicates. The draft gives every part its own source name and technical replicate 1.
- Minor: the method values of `20150322_CO_0339SaWa_QCAT_R49R52.raw` are taken from its sibling run. The CsCl and AQUA
  rows carry the genotype shared by both strains, because no source assigns wild type and SpaS(N258A)-FLAG to the runs.

The main finding of the first review (IP bait missing) is fixed: Table S4 assigns the bait to the ten IP runs, and
the second review confirmed it.

To unblock: correct the duration values or drop the column, merge the AQUA parts into one source per eluate with
technical replicates 1 to 3, and pass a new independent review. Then remove `blockers` and move the folder to
`datasets/`.
