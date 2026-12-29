# PXD039258 is blocked: failed review

Two independent review rounds returned FAIL on both SDRFs (`PXD039258.sdrf.tsv`, 165 DIA runs;
`PXD039258-dda.sdrf.tsv`, 13 DDA pool runs).

1. Round 1: the variable Acetyl (Protein N-term) modification was missing from both files, and all
   165 tumours in the DIA file had biological replicate 1 (both repaired, with the minor findings).
2. Round 2: the digest had been changed to Trypsin/P on the strength of another study's description of
   Spectronaut 14 defaults; no source for this study's search says so (repaired: Trypsin restored).

The second repair has not been reviewed. Nothing here is approved.

A fresh independent reviewer must still confirm:

- `comment[cleavage agent details]` is Trypsin (MS:1001251) in both files, and claim c14 and the
  limitations match it;
- the three modification values: Carbamidomethyl (C, fixed), Oxidation (M, variable) and Acetyl
  (Protein N-term, variable). The study only says Spectronaut default settings; the defaults are taken
  from other publications (PMC8842533, PMC12036054);
- the biological replicate numbering 1-165 of the DIA runs, taken from the trailing file number;
- the exclusion of the two `autoQC01` runs named pool9 and pool13.
