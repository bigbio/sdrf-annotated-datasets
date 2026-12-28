# PXD064651: blocked

Reason: the deposit uses IBT 16-plex labelling for six mucus samples (control C1-C3, Vibrio-infected T1-T3), and no public source read states which reporter channel carries which sample.

Unblock: the submitter provides the IBT16plex channel-to-sample table (channel tag for each of C1, C2, C3, T1, T2, T3, and what the other ten channels hold), or a deposited IQuant configuration or result file that names the samples per channel.

## Checked
- PRIDE record and file list: https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD064651 . No publication is linked; no sample sheet is listed.
- Mascot result archive https://ftp.pride.ebi.ac.uk/pride/data/archive/2025/07/PXD064651/dat.tar.gz : one member (a .dat file). Its search parameters state QUANTITATION=None; no channel-to-sample entry was seen in the header read (first 2 MB; the whole member was not searched).
- Peak list archive mgf_1.tar.gz: one member, 23P0238_all.mgf.
- Raw archives Rawdata_1-3.tar.gz: member names seen before the listing was stopped are 23P0238_1, _2, _4, _5, _6, _8, _9 and _10 (.raw); the listing is incomplete.
- Europe PMC search (accession; oyster, mucus, Vibrio proteomics; author query) and Crossref title search: no publication for this deposit found.
- https://europepmc.org/article/PMC/PMC11432763 (C. gigas mucus peptides, 2024): a text search found no mention of an accession, IBT or the Vibrio strain.

## Noted for a later annotation
- Raw header of 23P0238_1.raw: Q Exactive HF-X (the PRIDE record says Q Exactive HF).
- Mascot parameters: trypsin, precursor 10 ppm, fragment 0.02 Da; fixed Carbamidomethyl (C), IBT16plex (K), IBT16plex (N-term); variable Oxidation (M), Deamidated (NQ), IBT16plex (Y).
- The PRIDE record lists Crassostrea gigas x C. angulata and Tridacna crocea as organisms, while title and protocols say C. gigas; it lists iTRAQ, while protocols and search parameters say IBT 16-plex.
- The protocol states 20 fractions; the raw file names seen are numbered up to 10.
