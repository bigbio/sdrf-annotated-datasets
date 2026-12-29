# PXD058083 - BLOCKED (no SDRF built)

Reason: no source links the 28 raw files to samples.

The study measures the ratio of two recombinant human tubulin mutants (alpha-E254Q and alpha-E254N) in microtubules
polymerized from a 20:80 mixture, and in unpolymerized calibration mixtures (Methods: 0:100, 5:95, 10:90, 20:80, 35:75,
50:50), with technical and independent replicates. The files carry only facility sample numbers: `2022MQ060_JUES_001` to
`006`, and `2023MQ046_JUES_001` to `016`, some with `a`/`b`, plus a suffix such as `1ug` or `10pto` (`pto` is not explained).

Checked:

- PRIDE record, protocols and file list
- paper (PMC11893814), its supplement, reporting summary, peer review file and source data. The sheet "Fig S4" has only
  per-mixture values, standard deviations and the regression line, no file or sample numbers.
- raw-file headers of all 28 runs (sample fields are empty or repeat the file name)
- the deposited Proteome Discoverer .msf files (workflow name and input file only repeat the file name)

The measured mutant ratio could suggest a mixture for some runs. It cannot separate the 20:80 calibration mixture from
the 20:80 microtubules, so no map was inferred.

Unblocks with: a table from the submitters that gives the actual mixture, form (microtubule pellet or free tubulin), experiment and
replicate for each sample number.

For whoever continues:

- The six 2022MQ060 runs were acquired on an Orbitrap Eclipse, the 22 runs of 2023MQ046 on an Orbitrap Fusion Lumos (raw
  headers). The paper and PRIDE name only the Lumos.
- All runs: DDA, HCD 28%, MS2 in the ion trap, MS1 350-1400 m/z. PRIDE lists the experiment type as SRM/MRM.
- Search (.msf): 7 ppm, 0.5 Da, carbamidomethyl (C) fixed, oxidation (M) and acetyl (protein N-term) variable.
- `015a` was injected twice (`_02_20pto`, `_03_30pto`), and there is no `015b`.
- The mixtures disagree: Methods list 0, 5, 10, 20, 35 and 50% E254Q, Supplementary Figure 4 and its source data show 10,
  20, 30, 40 and 50%. It is not known which mixtures were deposited.
- The searches of 2022MQ060 were run with Proteome Discoverer 3.0, those of 2023MQ046 with 2.5. The paper names 2.5.
- Replicate numbers disagree: Methods say two independent replicates, the legend of Supplementary Figure 4 says three.
- The proteins are recombinant human tubulin made in insect cells (High Five).
