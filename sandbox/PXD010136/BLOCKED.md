# PXD010136

Reason: no-channel-map. The deposited run sets cannot be linked to the SILAC experiments, so the strain in the medium and heavy channels of any run is not known.
Unblock: the submitter provides, for each deposited run set (CB-1-3 ... CB-19-20, SEC_Silac), the Table S1C experiment id and the technical and biological replicate, and explains the 11 search folders against the 10 samples.

## Checked
- PRIDE record and file list (127 run archives: CB-* archives that bundle several .d fraction runs, and 60 single-run SEC_Silac archives).
- Paper (PMC8042767) and its supplementary PDF. Table S1C gives the labelling: L is the pooled Scer and Suva parents; M and H are Scer/H1, Scer/H2, Suva/H1, Suva/H2 (two technical replicates each), and Scer/Suva twice. It does not name any file.
- figshare supplementary data: the first data set holds only aggregated profiles (hybrid or parent, species, fraction); the other sets were not downloaded.
- parameters.txt and summary.txt of the deposited MaxQuant archives: Lys4/Lys8, LysC/P; experiment names are raw file names only.
- The code repository linked by the paper was not read (access not permitted in this session).

Inferring the channels from species-specific intensities was not done: it is not a documented map and could not separate the hybrid crosses or replicates.
