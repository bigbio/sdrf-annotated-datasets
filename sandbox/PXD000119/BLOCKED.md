# BLOCKED: PXD000119 - gel spots without a documented source gel or treatment

Nano HPLC Chip Ion Trap MS/MS of human pancreatic cancer cells (Panc1, untreated or treated with the CB1 agonist
arachidonylcyclopropylamide (ACPA) or the CB2 agonist GW405833 (GW)).
Paper: Brandi J et al., Electrophoresis 2013, 34(9-10):1359-68, PMID 23463621, https://doi.org/10.1002/elps.201200402

## What the deposit contains

- 59 Bruker esquire 6000 ion trap runs, `1202.yep` to `8201.yep`. The names are four-digit 2-DE spot numbers;
  one name has a suffix (`3607.yep` and `3607tot.yep`).
- 59 PRIDE XML files (`PRIDE_Exp_Complete_Ac_28071.xml.gz` to `28129`) with derived mzTab and MGF files. No sample sheet.

Each run is one protein spot cut from a 2-DE gel. The study has three groups of cells (untreated, ACPA, GW) and two
protein profiles (total proteins and phosphoproteins).

## What is missing

The group, the replicate culture and the gel from which each spot was cut. The treatment is the only variable of the study,
so an SDRF would have to leave it empty for all 59 rows or guess it.

## What was checked

| Source | Result |
|---|---|
| PRIDE record, https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD000119 | says only "Panc1 cells (untreated or treated with ACPA or GW)"; sample processing protocol "Not available" |
| PRIDE file list, https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD000119/files/all | spot numbers only |
| Headers of the PRIDE XML files, https://ftp.pride.ebi.ac.uk/pride/data/archive/2014/07/PXD000119/ | all 59 read: every file has the sample name "Panc1 cells", an empty sample comment and the staining "SYPRO Ruby"; none names a treatment or a gel |
| Raw file `3607tot.yep` (complete) and the first 3 MB of `1202.yep` and `3607.yep` | no readable sample name, comment or file path |
| Paper | subscription only, no copy in PMC, Europe PMC or the repository of the University of Verona (http://hdl.handle.net/11562/611954); only the abstract could be read |

A second problem: for part of the files the title inside the PRIDE XML (`ShortLabel`) and the searched file
(`nameOfFile`) name different spots, for example title 3810 with `3616.dat`, title 3901 with `3809.dat`, title 5302 with `5208.dat`.

## To unblock

The Methods and the spot tables of the paper (which gels were used for spot excision, and whether spots were cut from one preparative
gel or pooled from several groups), or a list from the authors: spot number, gel, treatment, replicate.
If the spots come from a pooled or a single preparative gel, all 59 runs can be annotated with that one origin.
