# PXD025809: not ready for datasets/

The text below is the annotating agent's report.

# PXD025809: BLOCKED (number of independent pull-downs has no source)

Study: GST pull-down of S2 lysate with Hecw (CG42797) WW domains (Fajner et al., Nat Commun 2021, PMC8446043).
Run-to-group mapping IS established, from the mzIdentML source paths and raw headers:
- Experiment VF, 2016-06-14: std_04 = GST (well b10), std_05 = WT (b11), std_06 = mut (b12).
- Experiment EM, 2016-08-02: EM_SP_GST_01/02 (well h9), WT_01/02 (h10), Mut_01/02 (h11). _01/_02 are two injections of the same well, i.e. technical replicates.
Unresolved: the paper, supplement and reporting summary do not say how many independent pull-downs were analysed by MS, so VF and EM cannot be asserted as independent biological replicates. The 'mut' bait is not described in the paper.
A curator who accepts VF and EM as two independent preparations can build 9 rows from the mapping above.

Also: raw headers give Q Exactive HF (paper says HF-X). Search: trypsin, 2 missed cleavages, Carbamidomethyl fixed, Oxidation M and Acetyl N-term variable, 5 ppm / 10 ppm.
