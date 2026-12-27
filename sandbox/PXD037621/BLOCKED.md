# PXD037621 - blocked: TMT channel to group assignment is not published

PRIDE: https://www.ebi.ac.uk/pride/archive/projects/PXD037621
Paper: PRDM1/BLIMP1 and the USP22-SPI1-PD-L1 axis in HCC, Nature Communications 2022,
https://doi.org/10.1038/s41467-022-35469-x (PMC9744896). The PRIDE record instead links an unrelated
2019 Hepatology paper (10.1002/hep.30671).

## What is missing
The study compares Hep3B cells stably overexpressing PRDM1 (BLIMP1) with vector control cells, three
replicates per group, labelled with TMT and measured in one set. No source says which of the reporter
channels 126-131 carries which group or replicate. No SDRF is built.

## What was tried
- Paper full text: states the design (three replicates per group) but gives no labelling layout.
  Figure 3b is a heat map with columns `vector#1-3` and `PRDM1#1-3`, without channel names.
- Supplement: the two study PDFs with tables and review correspondence, the reporting summary and the
  source-data workbook (its `Figure 3` sheet starts at panel 3c). No proteomics table with channels was found.
- Deposit: 10 raw files and `P20210703105_F.msf`. The msf (read by HTTP range requests) has the study
  definition with a 6-plex TMT quantification method (126, 127, 128, 129, 130, 131), but its samples are only
  named `P20210703105_F - [126]` to `- [131]`, with no factors.
- `sdrf-tools channel-evidence PXD037621`: only the paper and the record as sources.
- Assigning channels from reporter abundances (for example matching the heat map, or PRDM1 protein level)
  was not done: that is inference from abundance patterns.

## What would unblock it
The channel to sample table (126-131 to vector 1-3 and PRDM1 1-3) from the submitter or the service
provider named in the paper (Shanghai Applied Protein Technology), or the Proteome Discoverer `.pdStudy` /
`.pdResult` with named samples and factors.

## Facts already established, for the next annotator
- Instrument: the msf input-file table records `Q Exactive HF-X Orbitrap`; PRIDE and the paper say Q Exactive.
  Raw headers were not read.
- The msf study lists 13 input runs: F1-F10 plus `F1_fc`, `F5_fc`, `F7_fc`. The deposit holds 10 files. By byte size,
  the deposited `F5.raw` and `F7.raw` match the msf's `F5_fc.raw` and `F7_fc.raw`, and the other eight match
  the files of the same name. `F1_fc.raw` and the first `F5`/`F7` runs are not deposited.
- Search (msf workflow): Trypsin, 2 missed cleavages, precursor 20 ppm, fragment 0.1 Da, fixed TMT6plex (K,
  peptide N-term) and Carbamidomethyl (C), variable Oxidation (M), Swiss-Prot human. The paper names Mascot and
  Proteome Discoverer 1.4; the msf was written by Proteome Discoverer 2.4.
- Cell line: Hep3B (ATCC HB-8064, Cellosaurus CVCL_0326). Preparation: SDT lysis with DTT, FASP trypsin
  digestion, high-pH reversed-phase fractionation into 10 fractions.
