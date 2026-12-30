# MSV000091637: Data files for Cu and Fruc rat ileum proteomics

Reason: TMT10plex study with no recoverable channel-to-sample map. The deposit is 56 Thermo .raw files (2 TMT sets x 28 high-pH fractions) plus ccms_parameters/params.xml: no search output, sample sheet or design file. The origin paper (PMID 38999831, PMC11242941) states only that TMT126 is the pooled reference in each set and that the other reagents were randomly assigned to 18 ileum samples split at random into two sets. Neither the Methods, the figures inspected nor Supplementary Tables S1/S2 say which channel or set holds which sample. All 18 non-reference channels are therefore unassigned, and neither diet, fructose exposure nor sample identity can be given to any of them.

Unblock: Ask the corresponding author (Ming Song, University of Louisville) or the MassIVE submitter (Jian Cai) for the TMT labelling sheet of both sets. The S1-ratio reconstruction can then cross-check 10 of its entries.

## Checked

- `https://massive.ucsd.edu/ProteoSAFe/dataset.jsp?accession=MSV000091637` (repository)
- `MassIVE PROXI record for MSV000091637 (no associated publication; modification 'TMT 10plex')` (repository)
- `Deposit file list (57 files) via datasetcache.gnps2.org; direct MassIVE FTP listing timed out` (repository)
- `ccms_parameters/params.xml (raw file list and submitter fields only)` (repository)
- `Raw headers, first 3 MB of 180928TMT10-Set1-02.raw and 181005TMT10-Set2-02.raw (sample comment gives set and fraction only; the other 54 headers were not read)` (repository)
- `https://doi.org/10.3390/nu16132083` (publication)
- `Supplementary Tables S1 and S2 (MDPI archive): sheet names, leading rows and a scan of workbook strings` (repository)
- `Data Availability statement: 'All data are contained within this manuscript' (no external repository)` (repository)
- `Europe PMC searches for the accession and for related Song/McClain proteomics papers (no other source of the map found)` (publication)
- `sdrf-tools channel-evidence MSV000091637 (failed: PRIDE has no such project, HTTP 404)` (repository)
