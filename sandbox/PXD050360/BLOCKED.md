# PXD050360 - BLOCKED (no SDRF built)

Mouse vessel proteome, critical limb ischemia and Etrinabdione (VCE-004.8), DDA-PASEF (PMC11539538, doi 10.1186/s12967-024-05748-w).

Established: 19 deposited mzML (no vendor raw files). MSstats.csv assigns 15 runs to samples 1-5 (three injections each) and 4 runs to a QC pool. Search: trypsin and Lys-C, 20 ppm, carbamidomethyl C fixed, oxidation M and protein N-terminal acetylation variable.

Reason: no source assigns samples 1-5 to a treatment group.
- The paper reports four groups (sham or CLI, with or without VCE-004.8; Fig. 11B), the deposit has five numbered samples.
- MSstats.csv Condition equals the sample number (1-5), so it carries no group.
- Manuscript methods and results, supplement list (primer table and three figures), fragger.params and fragpipe.workflow were checked; Europe PMC supplementaryFiles did not return an archive. The supplement files themselves were not opened; their legends describe cell experiments only.
- Fig. 11B shows group means only; matching them back to samples would be inference.

To unblock: the authors' table of sample number to group (and animal) for SOL2022035 samples 1-5.
