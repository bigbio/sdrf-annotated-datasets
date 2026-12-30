# PXD034083

Reason: spec-limitation. 187 of 188 runs are MS1-level LC-MS glycopeptide profiling runs; the required comment[proteomics data acquisition method] allows no reserved word and has no truthful PRIDE term. Also no-sample-map for 43 runs (42 kif runs, P085R).

Unblock: a specification or PRIDE ontology change that adds an MS1-only acquisition term (or allows "not applicable"); the submitters state what the kif file names encode and which participant P085R is.

## Detail

- MS proteomics: yes. Human plasma, Con A enrichment of complement C3, Glu-C digest, HILIC-SPE, nano-LC-ESI Q-TOF (Bruker). PRIDE lists maXis; the article says Compact, and the raw headers read contain "compact".
- The article describes MS/MS (data-dependent, top 3) only for glycopeptide annotation. C3_MS_MS.baf is that kind of run (method "cs c3 human msms v1.m"); the sample runs use "Captive _Spray_hIgG v1.m".
- Recoverable sample map (144 runs): supplementary Table S6 (mmc3.xlsx) gives ID, sex, age, plate and group (T1D or control sibling) for 145 participants. 135 file names match an ID exactly and 9 match with an added R (stored in a "repeatovi" folder in the one header read).
- P085R: not in S6. S6 ID P036 has no file. Do not assume they are the same person.
- kif16-kif29, suffix _1 to _3 (42 runs): probably the 14 men sampled at baseline, 6 and 10 weeks, but no source read says so.
- C3_MS_MS.baf alone could be described as DDA, but a one-run SDRF would not describe the dataset; its original name in the header (Gluc_10_1_2) does not clearly identify the sample.
- Companion PXD035126 (already in datasets/) holds different runs; not a duplicate.

## Sources

- https://www.ebi.ac.uk/pride/archive/projects/PXD034083
- https://europepmc.org/articles/PMC9538898 (PMID 36031042, doi:10.1016/j.mcpro.2022.100407)
