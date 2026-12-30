# PXD039364: Mocetinostat activates Kruppel-like factor 4 and protects against tissue destruction and inflammation in osteoarthritis

Reason: Multiplexed TMT study (one set, 8 raw files) with no recoverable channel-to-sample map. No public source states which TMT channel holds which sample. The deposited Proteome Discoverer export reports only four grouped abundances (24hr, 24hr_Tx, 4hr, 4hr_Tx), with no per-channel columns; the paper (Methods, legends, supplements) names no channel, and the 4 h arm does not appear in it. Needed: the TMT channel (TMT10plex per the instrument method name '180min_TMT-10.meth' and the MassIVE parameter 'TMT 10plex') for each of the 24 h DMSO, 24 h mocetinostat, 4 h DMSO-side and 4 h treated samples, including any unused channel. Also needed: cell line, dose and vehicle for the 4 h samples, which the paper does not describe. Deduction, not evidence: if the 24 h groups are the paper's n=3 each and the set is a 10-plex, the two 4 h groups would have 2 channels each (both have CV values, so at least 2); this still assigns no channel.

Unblock: Submitter (Daniel McClatchy / Martin Lotz lab, Scripps Research) supplies the channel-to-sample table, or the Proteome Discoverer study definition (.pdStudy/.pdResult, 20220822_NoStatsUnmod) with per-channel quan values, plus the description of the 4 h samples.

## Checked

- `https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD039364` (repository)
- `MassIVE MSV000091049 file list (GNPS dataset cache and params.xml)` (repository)
- `ftp://massive-ftp.ucsd.edu/v05/MSV000091049/ccms_parameters/params.xml` (search-output)
- `ftp://massive-ftp.ucsd.edu/v05/MSV000091049/search/RESULTS_massiveUpload20230111.xlsx` (supplementary)
- `ftp://massive-ftp.ucsd.edu/v05/MSV000091049/raw/20220822_U-1.raw (first 4 MB, header and method)` (raw-file)
- `https://doi.org/10.1172/jci.insight.170513 (PMC10544226)` (publication)
- `JCI Insight supplements: supplemental PDF, Tables S5-S12, Table S17, supporting data values` (repository)
- `sdrf-tools channel-evidence PXD039364` (repository)
- `External code/data repositories cited by the paper` (repository)
