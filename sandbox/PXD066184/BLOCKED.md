# PXD066184: blocked, no TMTpro channel-to-sample map

Primary mouse (C57BL/6J) hepatocytes, TMTpro, phosphoproteome and total proteome,
four treatment groups (Mock, Mn, Ins, MnIns). Paper: PMID 42873984, DOI 10.1172/JCI200951.

## Why no SDRF
No public source says which TMTpro channel holds which treatment or replicate, how
many channels were used, or how many replicates each group had. A TMT SDRF needs
one row per channel, so none was written.

## Sources checked
- PRIDE record and file list: 14 raw files (eb13086, eb13087, eb13089 to eb13100)
  and 14 mzIdentML files. No sample sheet or design file.
- mzIdentML 26031_eb13086_tc1319_phos: peptide identifications and search inputs;
  no sample or channel assignment seen. The other 13 were not opened.
- Paper text and supplement from PMC13869413 (two PDFs, five workbooks). The
  phosphosite table (Supplemental Table 4) gives group averages only. No TMT
  channel labels (126 to 135) were found in the PDF text.
- GEO GSE302714 is the RNA-seq of a separate experiment and was not used as a map.
- `sdrf-tools channel-evidence` did not finish (www.ebi.ac.uk read timeout).
  www.jci.org is not allowed by the session network settings.
- Raw file headers were not read.

## What would unblock it
The submitters' TMTpro layout: channel to treatment and replicate, for the plex (or
for each plex, if more than one), and which files are phosphopeptide runs and which
are total proteome fractions.
