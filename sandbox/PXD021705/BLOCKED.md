Reason: files-missing. The search output lists 20 fraction runs (P180014_1.wiff to P180014_20.wiff); the deposit holds only Rawdata_2..5.tar.gz, and only runs 6, 13, 17 and 20 could be confirmed as deposited.
Unblock: the submitter deposits the missing runs (likely a Rawdata_1.tar.gz) or gives the member list of each archive; alternatively a curator streams the archives (5.6 GB) and lists their members.

Checked:
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2020/11/PXD021705/ (directory listing and README.txt: four raw archives; Rawdata_1.tar.gz returns 404)
- first 3 MB of each archive (first member names) and gzip size trailers (about 2.6-3.3 GB uncompressed each, consistent with four runs per archive; an inference)
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2020/11/PXD021705/F17FTSNCKF3699_I-vvSrl011_rep1-peptideSummary.txt (20 run names)
- PMC7674209 (channel map complete: 113/115 control, 114/116/118 low silicate, 117/119/121 low temperature)

The draft SDRF (4 verified runs x 8 channels) needs only the remaining fraction rows once the files are established.
Instrument: TripleTOF 5600 (paper, .wiff files); the PRIDE protocol text describing a Q Exactive is wrong for these files.
