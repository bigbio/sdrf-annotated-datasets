# PXD037118 - blocked

Reason: no-channel-map - no public source says which TMT 10-plex channel holds which of the nine samples or the pool.

Unblock: the submitters (Centre for Omic Sciences / Vall d'Hebron Research Institute) provide the labelling table (the "Table 3" the PRIDE protocol refers to): for each of 126, 127N ... 131 the cell line, condition and biological replicate, and which channel is the pool.

## Established

- Human cell-culture quantitative proteomics, TMT 10-plex, one labelled mixture: nine samples (three conditions) plus a pool of all nine; 12 Off-Gel fractions; LTQ Orbitrap Velos (the paper says Velos Pro); paired CID (identification) and HCD (quantification) MS2.
- The paper (PMID 36428603, doi:10.3390/cancers14225511) reports proteomics of HTB-43 (FaDu) and CCL-138 (Detroit 562), parental and cisplatin-resistant, and cites PXD020159 and PXD037118 together. PXD020159 is described by its own paper as CCL-138, so PXD037118 is presumably HTB-43. No source states this per accession, and no source names the three conditions of PXD037118.
- The deposit holds P3036_rawdata.rar and one Proteome Discoverer 1.4 result (.msf). The .msf lists 12 searched files, TMT-plex-cell-F01.raw to TMT-plex-cell-F12.raw (F06 carries the suffix _171102153741). The RAR contents were not listed.
- Search settings in the .msf: trypsin, 2 missed cleavages, precursor 10 ppm, fragment 0.8 Da (CID) and 20 mmu (HCD); fixed Carbamidomethyl (C), TMT6plex (K, any N-term); variable Oxidation (M), Acetyl (N-term).
- The .msf quantification method has ten tags (126, 127_N ... 131) and ratios of each against 126. It carries no sample names. That 126 is the pool is not stated by any source found.

## Sources tried

1. PRIDE record and file list: the protocol cites "Table 3" for the labelling, which is not deposited.
2. Full text of PMID 36428603 (PMC9688094): no channel table.
3. Its supplement (publisher zip, one PDF): Table S6 gives fold changes resistant versus parental only; no channels.
4. The deposited .msf: file list, search settings and quantification method only.
5. PXD020159 (same group): its paper (PMC7694336) and supplement (spreadsheets and PDF) give no channel assignment. The channel map of datasets/PXD020159 in this repository is recorded there as an inference from the column order of a result table; it was not carried over, and it concerns a different mixture.
6. The code repository cited in the paper (github.com/lisy87/Differential_Expression) is cited for the RNA-seq workflow only and was not searched.

No partial SDRF is provided: every channel row would need an invented sample identity.
