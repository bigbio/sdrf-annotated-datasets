# PXD014357: blocked, no run-to-sample map

Pulsed SILAC time course in *Saccharomyces cerevisiae* (Riba et al. 2019, PNAS, doi 10.1073/pnas.1817299116).

**What is missing.** The record has 42 raw files, `015_1_C16.raw` to `056_1_C16.raw`. The paper describes three
strains (BY4741 wild type, rpl6a deletion, rpl7a deletion), seven time points and three biological replicates, which
is 63 samples. No source says which 42 of them were deposited, or which run belongs to which sample.

**What was checked.** PRIDE record and protocols; the paper; the SI Appendix and Datasets S1 to S8; the code repository; the deposited
mzTab (run 036 only); the headers of all 42 raw files (run number and project name only).

**What would unblock it.** A table from the authors with strain, time point and biological replicate for runs 015_1 to
056_1.

**For the next curator.** The raw headers name a Q Exactive HF and NCE 28; the record says Q Exactive and the paper NCE 27.
