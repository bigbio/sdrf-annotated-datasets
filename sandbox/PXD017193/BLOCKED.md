# PXD017193: blocked

**Reason:** No source states which biological sample the four NCE 46/50 runs of the fraction E3 collision-energy scan hold (which of the two replicates), and no source states whether the duplicates of the four ADMA immunoaffinity runs are biological or technical. An SDRF cannot leave this unstated: every row needs a source name, which says that runs share a sample or do not.

**Unblock:** The submitters (or the journal article, doi:10.1021/acs.jproteome.0c00116) state, per RAW file, which preparation it holds: the replicate type of 20191125-ADMA-IAP-{26,32}NCE0{1,2} and the sample of 20190927_SCX_E3_HCD46_* and HCD50_*.

## Affected runs
- 20191125-ADMA-IAP-26NCE01-05.raw, 26NCE02-07.raw, 32NCE01-04.raw, 32NCE02-08.raw
- 20190927_SCX_E3_HCD46_1-09.raw, HCD46_2-12.raw, HCD50_1-10.raw, HCD50_2-15.raw

## What was checked
- PRIDE record and file list: https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD017193 ; says nothing on replicates.
- File table of contents: https://ftp.pride.ebi.ac.uk/pride/data/archive/2020/05/PXD017193/Pride_File_Table_of_Contents.csv ; "in duplicate" only.
- Preprint full text: https://www.biorxiv.org/content/biorxiv/early/2020/02/14/2020.02.14.949255.source.xml ; no replicate type for the IAP runs.
- Supplement PDF: https://ndownloader.figshare.com/files/22852811 ; "two biological replicates" for SCX data only (Figures S3-S5), plotted for NCE 26-42 in the scan.
- Supplement tables: https://ndownloader.figshare.com/files/22852805 ; a Replicate column (1/2) for IAP runs without a replicate type; NCE 46/50 runs are not listed.
- Journal article: https://doi.org/10.1021/acs.jproteome.0c00116 ; closed access, not read.

## Draft
The draft SDRF is kept. Its biological replicate and source name values for the eight runs above are not supported and must not be used. Its pairing of replicate N across NCE values is also an assumption.
