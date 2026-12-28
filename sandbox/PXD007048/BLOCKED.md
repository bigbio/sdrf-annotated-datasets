# PXD007048 - BLOCKED (no donor-to-TMT-channel map)

## What is established
- Human (Homo sapiens) bone marrow proteomics of ageing: six cell populations (CD34+ HPC, lymphocytes, monocytes/macrophages, granulocytic precursors, erythroid precursors, cultured MSC) from 59 donors, 270 samples analysed. PMID 30275468, doi:10.1038/s41467-018-06353-4.
- TMT 6-plex: 126 is the cell-type-specific internal standard (pool of cord blood and bone marrow cells); 127-131 hold five donor samples per experiment (paper Methods).
- Deposit: 1079 raw files, 60 TMT experiments (ERP 11, LYM 11, GRA 10, MON 10, MSC 10, HPC/"HSC" 8), nominally 18 pooled fractions each (ID_01-ID_18). pool25 GRA and pool101 ERP have no ID_18; pool15 GRA has an additional ID_FT file. Experiment, cell type and fraction are readable from the file names (see pools.tsv).
- Search and acquisition: Orbitrap Velos Pro (paper; PRIDE lists LTQ Orbitrap Velos), HCD NCE 40, Lys-C then trypsin, Proteome Discoverer 1.4.1.14 with Mascot 2.5.1; carbamidomethyl (C) and TMT6plex (K, N-term) fixed, oxidation (M) variable. MaxQuant 1.5.3.17 parameters (pool69) list the same modifications. Precursor tolerance conflicts between sources: paper "<20 ppm"; the deposited pool71 search file says 10 ppm; search file names carry 10-15 ppm.
- Donor age and sex are tabulated in Supplementary Table 1, but that table has no pool or channel assignment.

## Sources searched for the channel map
- PRIDE record and file list: no design file, sample sheet or SDRF among the deposited files.
- Paper full text; Supplementary Information (incl. Table 1), Peer Review File, Description of Additional Files, Supplementary Data 1-8: no pool/channel-to-donor table.
- Supplementary Software: the scripts read a workbook named SystemAge_Proteomics_Donor_Pooling_Scheme.xlsx, which is not included. This is the map that is needed.
- Code/data host named in the software README (http://vm-lux.embl.de/~romanov/systemAge_natComm/): not reachable (no response over http, 502 over https).
- A web-archive lookup of that host was refused by the network egress policy and was not pursued.
- Deposited search files, sampled: pool71 HSC .msf (first ~17 MB, which holds the TMT quantification method: default channel names 126-131, no sample names); pool69 ERP MaxQuant archive (summary.txt, parameters.txt: no sample annotation). The other .msf and MaxQuant archives were not opened.
- One web search for the workbook name: no copy found. The sdrf-tools channel-evidence helper failed with a lookup timeout.

Reason: the deposit and publication do not say which donor is in channels 127-131 of any of the 60 experiments. Only the reference channel 126 is established. 60 x 5 = 300 donor channels against 270 analysed samples also means some channels hold excluded or unused samples that cannot be identified.

Unblock: the authors supply SystemAge_Proteomics_Donor_Pooling_Scheme.xlsx (or a table of pool, channel, donor ID, cell type, with donor age and sex).

## Public sources
- https://www.ebi.ac.uk/pride/archive/projects/PXD007048
- https://doi.org/10.1038/s41467-018-06353-4 (PMC6167374)
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2018/07/PXD007048/
