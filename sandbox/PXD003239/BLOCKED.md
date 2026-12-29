# PXD003239 BLOCKED (duplicate)

Reason: duplicate. PXD003239 is a later deposit of the study already annotated as PXD000262 (same publication, PMID 23242552; cross-linked in PRIDE). 135 of 168 raw file names are shared (131 with identical size), plus PT1662S2FP1B11 as a gzipped copy.

Unblock: a curator decides whether PXD003239 gets its own SDRF. If yes, mq.zip/experimentalDesignTemplate.txt maps 137 files; the submitter has to identify the remaining 31.

## Checked
- PRIDE records and full file lists of PXD003239 and PXD000262.
- Paper (Europe PMC PMC3591657 full text).
- From mq.zip (range requests): experimentalDesignTemplate.txt, txt/parameters.txt, txt/summary.txt.
- First 256 KB of every PXD003239 raw file (acquisition time, method name, autosampler position).

## Facts for whoever takes this up
- Design: experiments 1, 2, 3 (the paper states three biological replicates), each split into TCL, CYTO, MEM, NUC, CYTOSKEL. SILAC: DMSO light, cycloheximide medium (Arg6, Lys4), MG132 heavy (Arg10, Lys8); 6 h treatment; U2OS.
- Deposited search: MaxQuant 1.3.0.5 (paper says 1.2.2.5), Trypsin/P, 2 missed cleavages, fixed N-ethylmaleimide (C), variable Oxidation (M), Acetyl (protein N-term), Deamidation (NQ), Gln->pyro-Glu, Phospho (STY); MS/MS 20 ppm (precursor 7 ppm is from the paper); instrument Q Exactive.
- Design files not deposited here: 031111_EXP187_C8 and the four experiment-2 cytoskeleton runs (all five are in PXD000262).
- Experiment 3 has two acquisitions of the same plate positions (PT1621, April 2012; PT1662, July 2012, different LC-MS method). Whether PT1662 is a re-injection is not stated.
- Files outside the design: PT1663 (24), PT1661 (4), 031111_EXP187_2 and _3, 101211_EXP183_550ng_1.

## Observed problems in the existing PXD000262 SDRF (not changed)
- comment[instrument] is LTQ Orbitrap (taken from the PRIDE field); paper and MaxQuant summary.txt of this study say Q Exactive.
- characteristics[biological replicate] is 1 on every row, although the study has three.
- SILAC channels and treatments are not split into separate rows.
