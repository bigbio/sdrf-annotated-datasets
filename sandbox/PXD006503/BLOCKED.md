# PXD006503: BLOCKED

Reason: no sample-to-file map. The two raw files are marked only _P and _F and no public source says what these mean.
Unblock: the submitter states, for each raw file, the cells used (FASN knockdown or control, donor), the role of P and F (sample, elution fraction or input), and whether a third run belongs to the study.

## Detail
- Files: E08301_1_4826_Bart_Ghesquire_P.raw (search F118095) and E08303_2p_4826_Bart_Ghesquire_F.raw (search F118098). Both: Q Exactive, HUVEC study, 2019 PRIDE release.
- The article describes one anti-malonyl-lysine peptide screen. It states that peptides were eluted in 3 fractions, but only 2 raw files are deposited.
- The _F run has 134 of 361 rank-1 passing PSMs with malonylation and matches 73 of 78 peptides of Table S1 (FASN-silenced cells). This is an inference for _F only.
- The _P run has 1 of 503 PSMs with malonylation. This does not show whether it is a control, an input, or another fraction.
- Raw header strings hold only file name and vial (GA7, GA8).

## Sources
- https://www.ebi.ac.uk/pride/archive/projects/PXD006503
- https://doi.org/10.1016/j.cmet.2018.07.019 (PMC8057116)
- https://ars.els-cdn.com/content/image/1-s2.0-S1550413118304625-mmc1.pdf
