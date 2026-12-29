# PXD030133 - blocked

**Project:** TMT proteomics of dry carrot seeds after priming treatments (CK, HYD, HEHP).

**Publication:** PMID 35222483, https://doi.org/10.3389/fpls.2022.824439

**Reason:** No source states which TMT channel holds which carrot seed sample, and the sources disagree on the labelling. The paper reports 9 samples (CK, HYD, HEHP x 3 biological replicates) labelled with a TMT 10-plex reagent (Thermo 90111); the deposited Proteome Discoverer output quantifies TMTpro (+304.207 Da) with 12 active channels (126, 127N, 129C, 130N, 130C, 131N, 131C, 132N, 132C, 133N, 133C, 134N).

**Unblock:** The submitters provide a channel to sample table (treatment and biological replicate for each channel), say what the channels beyond the 9 samples hold, and confirm the reagent kit.

## What was checked

- PRIDE project record: https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD030133
- PRIDE file list (10 raw files, Ef24ZS_bjhb1_1 to _10; one pepXML, one protXML; no design or channel table): https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD030133/files/all
- Paper full text, PMID 35222483: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8868939/fullTextXML
- Supplementary files (Tables 1-4 and the two data sheets; Tables 2-4 report fold changes between treatments, with no channel labels; figure images were not examined): https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8868939/supplementaryFiles
- First 600 kB of each search output (search settings and quantification method; no sample names or channel assignment seen there): https://ftp.pride.ebi.ac.uk/pride/data/archive/2022/04/PXD030133/

## Other points for a later annotation

- Organism: Daucus carota subsp. sativus (NCBITaxon:79200); dry seeds; treatments CK, HYD, HEHP.
- Instrument: the paper says Q Exactive Plus; PRIDE lists LTQ and Q Exactive HF. Raw headers were not read.
- Search: trypsin, 2 missed cleavages, 20 ppm precursor, 0.02 Da fragment; fixed carbamidomethyl (C) and TMTpro (K, peptide N-term); variable oxidation (M), protein N-terminal acetyl, Met-loss, Met-loss+acetyl.
- The 10 raw files are fractions of one pooled set (paper: twenty fractions combined into ten).
