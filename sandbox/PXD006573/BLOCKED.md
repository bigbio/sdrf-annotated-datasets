# PXD006573: blocked, the treatment of each sample cannot be established

Mouse liver from db/db mice treated with an LNA inhibitor of miR-676 or with a control LNA, with a
13C-lysine (Lys6) SILAC mouse liver spike-in. Awazawa et al., Nat Med 2017, doi:10.1038/nm.4420.

## What is missing

The deposit names the two groups `minus` and `plus`, in the raw file names and in the MaxQuant
experiment names (`minus_rep_02` to `minus_rep_05`, `plus_rep_02` to `plus_rep_05`). No source that
could be read says which of the two is LNA miR-676 and which is the control LNA. Either reading of
`minus`/`plus` is possible, so no SDRF was built.

## Sources checked

- PRIDE project record, protocols and file list, and the ProteomeXchange XML: both treatments are
  described; neither is linked to `minus` or `plus`.
- `Search.zip`: `parameters.txt`, `summary.txt`, `proteinGroups.txt` header and `tables.pdf` use only
  `minus`/`plus`.
- Headers of all 97 raw files (first 3 MB each): method and file paths, no treatment name found.
- Paper: abstract only. It is not open access and has no PMC copy. The publisher hosts for the article
  and its supplement are not reachable from the annotation environment.

Protein abundances were not used to assign the groups.

## What would unblock it

One statement of which group is which, from the authors, or from the Methods, Source Data or a
supplementary table of the paper that uses the `minus`/`plus` names or gives per-sample values that
can be matched to `proteinGroups.txt`.

## Already established (ready once the groups are known)

- 8 liver samples, 4 per group (replicates 02 to 05), 12 high-pH fractions each: the file to
  experiment and fraction map is in `txt/summary.txt` of `Search.zip`.
- `..._minus_rep_03_58_170101171039.raw` is fraction 12 of `minus_rep_03` in the search.
  `..._minus_rep_03_58.raw` (acquired earlier) was not searched; its status needs a decision.
- Each file holds the db/db liver sample (light) and the SILAC mouse liver spike-in (Lys6 heavy).
- Q Exactive Plus (all raw headers). MaxQuant 1.5.3.8, LysC/P, up to 2 missed cleavages,
  Carbamidomethyl (C) fixed, Oxidation (M) and protein N-term Acetyl variable, 20 ppm fragment tolerance.
- db/db mice, weekly intraperitoneal LNA (5 mg/kg) for 2 weeks from 8 weeks of age, liver taken after
  a 6 h fast (PRIDE sample protocol).
