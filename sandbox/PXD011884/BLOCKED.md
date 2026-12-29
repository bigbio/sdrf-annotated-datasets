# PXD011884 - BLOCKED (runs only inside archives)

Marine cyanobacterium Synechococcus sp. WH8102 grown on nitrate or urea at 22, 25 and 28 degrees C (22 degrees C: urea only in the labelling set), two biological replicates per condition, IBT 10-plex labelling, high-pH fractionation into 20 fractions, DDA on a Q Exactive family instrument (Li et al. 2019, Front Microbiol, doi:10.3389/fmicb.2019.01976).

Reason: the deposit holds the raw data only as five tar.gz archives (Rawdata_1 to Rawdata_5). No record read lists their members. The search table shows 20 inputs, but the run names, the archive each run is in and each run's fraction number cannot be established without reading about 9 GB of archives. Using the archives as data files would require invented fraction identifiers. Only the first member of each archive was seen (P170105_1, _13, _17, _20, _6 .raw).

Unblock: a member listing of the five archives with fraction numbers (submitter), or individual .raw files in the deposit. A curator able to stream the archives could list the names.

Already established: the channel-to-sample map for all ten channels is in the paper (draft in PXD011884.channel_map.draft.tsv).

Open points for whoever builds the SDRF:
- PRIDE lists Q Exactive; the paper says Q-Exactive Plus.
- PRIDE has no IBT channel terms; a custom label such as IBT114 gives only a validator warning.
- The paper says physiology data at 22 degrees C are absent for lack of cells, yet lists 22 degrees C urea samples in the labelling set.

Checked: PRIDE record, file list and FTP folder; paper full text (NCBI efetch; Europe PMC fullTextXML returned HTTP 500); Europe PMC supplementaryFiles (truncated download, from which Data_Sheet_1.PDF and Table_1.xlsx were recovered and read, with no run list); Table_2 and Table_3 were not read (PMC file links returned an HTML page instead of the files); deposited peptide and protein tables; first bytes of each archive.

https://www.ebi.ac.uk/pride/archive/projects/PXD011884
