# PXD020051: blocked (no channel-to-sample map)

ERR agonism in aging mouse kidney. Two TMT 11-plex sets, 24 RAW files. No SDRF was built.

## What is established

- 24 files, `20190624_Moshe_TMT_F1.raw` to `_F24.raw`. The deposited MaxQuant table has "Batch 1" and
  "Batch 2" reporter columns with 12 fractions each.
- Channel 11 is a reference pooled from 20 samples (PRIDE data processing protocol).
- Instrument: the F1 raw header says Orbitrap Elite, as does the PRIDE instrument field. The PRIDE sample
  protocol text says Q-Exactive HF.
- The abstract of the linked publication (PMID 37717940, DOI 10.1016/j.ajpath.2023.07.008) describes
  21-month-old mice, a pan-ERR agonist (SLU-PP-332, 8 weeks) and a STING inhibitor (C-176, 3 weeks).

## What is missing

Which sample is in channels 1 to 10 of each set, and which raw files belong to which batch.

## What was tried

- PRIDE project record and full file list: no sample sheet or design file.
- `20190627_proteinGroups_Moshe_TMT_Total_Protein_Final.xlsx`: one sheet, reporter columns are numbered 1 to 11
  without sample names.
- `sdrf-tools channel-evidence`: only the PRIDE record was available to it.
- Publication full text: Europe PMC XML and supplementary API report that the article is not open access;
  europepmc.org, www.ncbi.nlm.nih.gov and www.biorxiv.org are not allowed by this session's network settings.
  The preprint (DOI 10.1101/755801) was therefore not read either.

## What would unblock it

- A channel-to-sample table for both sets from the submitter or lab, or
- the publication or preprint methods and supplement, if they state the channel assignment (free copies are
  listed at europepmc.org/articles/PMC10734281 and need that host to be reachable). The PMC open-access
  mirror (pmc-oa-opendata) has no PMC10734281 object.
