# PXD005470 blocked (partial annotation: two SDRFs built)

Reason: spec-limitation. `sdrf-tools rules` raises a label blocker on PXD005470-labelfree-ubiquitylome.sdrf.tsv because the PRIDE record lists iTRAQ; the deposited mqpar.xml shows these 24 runs are label-free. PXD005470-tmt-proteome.sdrf.tsv has no blocker.

Unblock: a curator accepts the label-free values despite the rule, or the submitter corrects the PRIDE quantification methods.

Note: the 24 label-free raw files have the same names and sizes as those of PXD005457. The published PXD005457 SDRF treats CK1-CK4 / Eth1-Eth4 as biological replicates; mqpar.xml in this deposit shows they are fractions 1-4.
