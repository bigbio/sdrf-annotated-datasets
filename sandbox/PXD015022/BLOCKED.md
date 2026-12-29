# PXD015022 - BLOCKED (no SDRF built)

Reason: the run-to-genotype mapping cannot be established.

- Design (paper, PMC7837686, Figure 1): label-free proteomics of isolated LIVER mitochondria from 5 wild-type and 5 homozygous NFU1 G206C female Sprague Dawley rats. The PRIDE text speaks of pulmonary artery smooth muscle cells; the paper states the proteomics used liver mitochondria.
- 10 raw files, numbered 1, 2, 4-11. Raw headers give only "Sample1".."Sample11" and autosampler positions; the folder name says "NFU-1_Liver_InSoln".
- Neither the paper, the supplement, the mzid files (sample category "Uncategorized Sample") nor the PRIDE record says which number is wild type and which is mutant.
- A spectrum-level search for the genotype-defining NFU1 peptide was tried on a few MGF files and gave no confident match. Rat Nfu1 was not in the searched database.
- Splitting the runs by clustering abundances would be an inference, not a mapping from a source.

To unblock: the authors' sample list (sample 1, 2, 4-11 to genotype).

Note for a later annotation: deposited search output gives 5 ppm / 0.25 Da tolerances in the file read (paper: 10 ppm / 0.5 Da) and carbamidomethyl Cys (the protocol says acrylamide alkylation).
