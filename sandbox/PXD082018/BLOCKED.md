# PXD082018: blocked (sample groups not defined)

Plasma exosome proteomics in chronic hepatitis B, 40 diaPASEF `.d.zip` runs on a Bruker timsTOF Pro.

## Why no SDRF was built

Run names, `SampleInfo.xml` and the deposited tables identify samples only as `Group x-y` (groups 1 to 6, sizes
10, 5, 5, 5, 5, 10). No public source states which group is which. The project describes a comparison of HBsAg-positive,
HBeAg-negative chronic hepatitis B patients with patients who achieved HBsAg seroclearance, but not how six groups map
to these states, or whether any group is something else (for example healthy donors or a treatment or follow-up arm).
Disease state and factor values would therefore be guesses.

## What was tried

- PRIDE project record and file list (no linked publication, no design file).
- `Individual_Intensity_Export.tsv` (sample columns are `Group x-y`).
- `231129-MZ-20968_ResultG1_6.tsv`, `ResultG1_23.tsv`, `ResultG23_45.tsv` (comparisons are labelled only
  `Gp6 / Gp1`, `Gp2+3 / Gp1`, `Gp4+5 / Gp2+3`).
- `SampleInfo.xml` read from three of the archives (Group 1-1, Group 3-3, Group 6-1): empty description fields.
- Europe PMC search and web search for a publication or preprint: none found.

## What would unblock it

A statement from the submitters or a publication giving, for each of Group 1 to Group 6, the clinical state (and
treatment or time point, if any) of its samples.

Also worth asking: the run deposited as `Group3-3` carries the sample ID `20231117_Kit56` in its `SampleInfo.xml` and
appears as `Kit56` in the intensity table. Please confirm that this run is sample 3-3.

## Technical values already seen

Human blood plasma exosomes; instrument method `dia-PASEF - long gradient.m` on a timsTOF Pro (the PRIDE instrument
field says maXis, which the run method paths contradict).
