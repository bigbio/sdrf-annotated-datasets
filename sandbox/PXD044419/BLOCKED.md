# PXD044419 BLOCKED

Crotalus durissus terrificus venom, TMTsixplex DDA on a Q Exactive HF-X. Related paper: Miyamoto et al., J Proteome Res 2026, PMID 42696654, PMC13640431.

## Reason

The TMT channel-to-sample map and the raw-file-to-sample map cannot be established from any public source. The brief does not allow guessing either one.

- **Raw files.** Four files: `20221003_Pool-TMT-Cdt_01` to `_04`. Each is one multiplexed TMT6 run.
  - The paper says samples were "analyzed in duplicate" and that each run is a pool of channels: a pooled global internal standard (GIS) in channel 126, and "individual samples ... distributed across channels 127-131".
  - Ten individuals (F1-F5, M1-M5) over two sets of five gives the likely design: one set of females and one of males, each run twice.
  - **Channel assignment.** No source says which individual is in which channel. Table S4 columns (Female1, Female1_2, ...) are ordered by individual and have no channel labels.
  - **File assignment.** No source says which raw file is which set or replicate. The deposited MGF (`Cdt_TMT_HFX.mgf`) carries the native names `Pool-Femeas-TMT-Cdt_01`, `Pool-Femeas-TMT-Cdt_02`, `Pool-Machos-TMT-Cdt_01` and `Pool-Machos-TMT-Cdt_02`. These suggest the raw files split into female and male sets. The MGF does not say how they pair with the deposited `_01` to `_04`, so file order would be a guess.
- **PD result files.** The deposited PD pepXML and mzid keep only the generic default (no per-channel sample names). The search summary lists the four deposited raw names and no sample map.

## Sources checked

- PRIDE project record (`evidence/pride.json`) and file list (`evidence/files.json`).
- Europe PMC full text (`evidence/manuscript.txt`).
- Europe PMC supplementary files, saved under `evidence/supp/`: SI PDF, Tables S1-S5 as XLSX, and the R script. Table S1 gives biometrics and locality per individual. Table S4 is the protein-level abundance table without channel labels.
- Deposited `TMT_Cdt_DB.pep.pep.xml`, `TMT_Cdt_DB.mzid` and `Cdt_TMT_HFX.mgf`.
- No external code or data repository is cited.
- A web search for the thesis the paper is based on found nothing.

## Not a duplicate

PXD040657 (peptidomics, DIA on a SYNAPT G2) is already in `datasets/`. It uses different raw files and a different experiment. PXD044419 itself is not annotated.

## Other points

- Individual age and sex are available from Table S1, and sex is fixed by the file grouping. Source names cannot be linked to channels or files without the map.

## What would unblock it

- A submitter statement, or a deposited design file, giving for each raw file (01-04) the TMT channel assigned to each individual (F1-F5 or M1-M5) and the GIS channel.
- Alternatively, a mapping of the native raw names (`Pool-Femeas-TMT-Cdt_01` and the others) to the deposited names.
- With either, an SDRF of 4 files x 6 channels = 24 rows can be built. The channel-126 GIS would be a pooled reference sample.
- Contacting the submitter (corresponding author of the paper) is the route.
