# PXD059923: in sandbox (the DDA SDRF failed its second review)

- `PXD059923-prm.sdrf.tsv` (39 rows, targeted runs): passed independent agent review.
- `PXD059923-dda.sdrf.tsv` (80 rows): failed two independent agent reviews, both on the cysteine modification.

## Reason
The DDA file declares carbamidomethyl as `MT=Variable` on all 80 rows. In the deposited PEAKS output (Dataset EV1B-F), 25 runs have only unmodified cysteine: MAB1, MAB11, MAB12, MAB16, MAB19, MAB21-MAB30, MAV4, MINT5, MTB9, MTB17, MTB18, MTB22-MTB26. 47 runs report every cysteine peptide carbamidomethylated, MAV6 and MAV7 mix both, and 6 give no cysteine evidence. The paper reports iodoacetamide alkylation but lists only methionine oxidation, and no search parameter file is deposited.

## What would unblock it
- The PEAKS parameter export per search, or confirmation from the authors of how carbamidomethyl was set for each run.
- Or a repair that does not declare carbamidomethyl for the 25 runs and records fixed versus variable as unresolved for the others, followed by a new review.

Also worth fixing then: the `mod-cys` conflict is marked resolved although it is not, and the limitations list MAV5 as having no PEAKS output although EV1E has rows for it.
