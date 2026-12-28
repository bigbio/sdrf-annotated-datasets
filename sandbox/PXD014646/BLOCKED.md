# PXD014646: BLOCKED

Reason: no-channel-map (no public source read assigns the TMT10 channels to samples); the time point (6 h or 10 h) of this accession is also not stated.

Unblock: a channel-to-sample table and the time point of runs esf_528 to esf_551, from the paper's supplementary information (open it in a browser: doi:10.1016/j.chembiol.2019.12.006) or from the submitters.

## What is established

- Homo sapiens, MIA PaCa-2 cells (PRIDE protocol). DMSO, XY-4-88 and XY-4-153 at 1.5 uM in biological triplicate and pomalidomide in singlicate.
- 24 raw files (esf_528 to esf_551), one search over all of them (run set wp-esf_036, 24 fractions), Orbitrap Fusion Lumos, SPS-MS3 TMT, Lys-C then trypsin.
- Search settings (pepXML, Proteome Discoverer 2.2): 10 ppm / 0.6 Da; fixed carbamidomethyl (C), TMT6plex (K, peptide N-term); variable oxidation (M), deamidation (N, Q), phospho (S, T, Y), protein N-terminal acetyl, Met-loss, Met-loss+acetyl.

## What was checked

- PRIDE project record and file list: no sample sheet or design file.
- pepXML search summary (head) and last records: no sample or channel names seen.
- Header of esf_528.raw (first 2 MB): TMT 10-notch method name, no sample names.
- Europe PMC: no PMCID, so no full text or supplementary files.
- Publisher (cell.com): HTTP 403; not retried by other routes.
- figshare search, OmicsDI, web search: no channel map found. proteomics.fischerlab.org: the fetched page had no readable content.
- Sibling accessions PXD014643 and PXD014549: file lists show only raw files, one pepXML each and, for PXD014549, a community SDRF.

## Note for the maintainers

The published datasets/PXD014549 SDRF assigns TMT126 to TMT131 in the order the conditions are listed in the protocol, and its evidence manifest has no claim for that assignment. It was not used as evidence here and should be checked.

No SDRF was written.
