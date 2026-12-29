# PXD018957: Mabscessus_Antibiotics_Proteomic_Analysis

Reason: Multiplexed TMT 10-plex study with no recoverable channel-to-sample map. MSV000085363 holds 24 Thermo RAW files (prefixes E1 and E2, 12 fractions each, apparently two 10-plexes) searched with Proteome Discoverer 2.1.0.81 using SPS-MS3 reporter quantification. The paper (Rojony et al. 2020, Microorganisms, doi:10.3390/microorganisms8050698) states that samples and a pooled internal standard were TMT10-labelled, under aerobic, anaerobic and biofilm conditions with no drug, amikacin or linezolid at 24 h, but gives no channel assignment, plex composition or proteomic replicate count. A 3 conditions x 3 treatments + 1 pool layout per plex would fill 10 channels, but that is an inference and does not say which channel holds which sample. The paper refers to supplemental data with normalized abundances across all groups, but no supplementary file could be found at the publisher or PMC. The mzTab and the PD report label quantities only as 126, 127N ... 131.

Unblock: Channel-to-sample table for each plex (E1, E2): TMT channel -> growth condition, antibiotic/control, biological replicate, and which channel is the pooled internal standard; Membership of the pooled internal standard; Alternatively the paper's supplemental abundance table with sample-labelled columns, or the PD .pdStudy/.pdResult with study factors; Contacts listed on the MassIVE record: the submitter and lab head (Gonzalez lab, UCSD); the paper's authors at Oregon State University (Bermudez lab)

## Checked

- `https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD018957` (repository)
- `https://www.ebi.ac.uk/pride/archive/projects/PXD018957` (repository)
- `https://massive.ucsd.edu/ProteoSAFe/proxi/v0.1/datasets/MSV000085363` (repository)
- `ftp://massive-ftp.ucsd.edu/v03/MSV000085363/` (repository)
- `ccms_parameters/params.xml` (repository)
- `result/Lia_Mabscessus_PSMs.mzTab (first 60 kB: metadata and column headers)` (repository)
- `other/Lia_Mabscessus.zip (central directory: per-PSM spectrum .txt/.emf files and index.html only; index.html search summary inspected)` (repository)
- `RAW header (first 3 MB) of raw/DG006028_Lia_Mabscessus_E1_A1.raw` (repository)
- `https://doi.org/10.3390/microorganisms8050698` (publication)
- `PMC7285101 open-access package (XML marks no supplement; only figure images as media); Europe PMC supplementaryFiles endpoint (HTTP 500), metadata hasSuppl=N` (publication)
- `Web search for an author thesis or dissertation with the channel layout (none found)` (repository)
- `PXD018956 (companion M. avium deposit): no record retrieved through MassIVE PROXI; a different experiment, so its layout would not establish this one` (repository)
