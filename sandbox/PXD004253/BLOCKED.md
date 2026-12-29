# BLOCKED: PXD004253 control design cannot be verified

The SDRF validates but is not ready for datasets/: which light-channel (DIMETHYL0) controls are the same sample is unknown.
Each of the 54 raw files holds one light control and one medium treated sample.

Two designs:

- A (the SDRF in this folder, as previously published): 54 distinct control sources, one per raw file.
- B (proposed in the review of PR 8384): 54 treated samples and 9 vehicle controls (3 times x 3 replicates),
  each control mixed into the 6 compound/level files of its time and replicate.

Unverified: both. The PRIDE record says only that light (control) and medium (treated) samples were mixed;
the abstract is silent; the file list and search output list 54 experiments without control identity.
The paper (Mol Cell Proteomics, PMC5217784) could not be read: fullTextXML returns HTTP 500 and
supplementaryFiles says the article is not open access.

To unblock: confirmation from the paper (PMC5217784, experimental design section) of how the controls were
prepared and mixed, quoted in the evidence manifest. Then:

- if 9 shared controls: merge the control sources, and give both rows of one run the same
  comment[technical replicate] (the rejected draft did not, and `sdrf-tools structure` failed on 45 files);
- if 54 distinct controls: keep this SDRF.

Either way, run a fresh independent review before promoting. Compound concentrations and vehicle are also
unknown, and the meaning of the digits in the raw-name codes (CA11, CS23, ...) should be checked in the paper.
