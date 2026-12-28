# PXD045836

Reason: no-channel-map. The single TMT set (MaxQuant TMT10plex, 4 fractions; reporters 1-9 carry signal in proteinGroups, reporter 10 about 25-fold less) has no stated channel-to-sample map. Figure 7a names three groups (GCA+siRNA-NC, NC (PBS), GCA+siRNA-PHB2) and the Figure 7d heatmap shows three columns each for NC and GCA, but no source assigns any sample to a TMT channel. Checked: PRIDE record and file list; article full text; Supplementary Information, peer review and reporting summary PDFs; all sheet names of the Source Data workbook (its Figure7 sheet holds no phosphoproteome data); mqpar.xml (experiment names empty) and combined/txt/proteinGroups.txt and Phospho (STY)Sites.txt headers (numbered reporters only) from search.rar; the archive member list has no sample sheet or design file. The article's data availability statement names no other proteomics repository or code.

Unblock: Submitter supplies the TMT10plex channel table for RE298TPST: for each of 126-131N the group (NC/PBS, GCA+siRNA-NC, GCA+siRNA-PHB2 or unused) and the biological replicate.

Notes for a later annotation (from search.rar mqpar.xml, which overrides the paper's prose):

- Mus musculus (3T3-L1 adipocytes per the paper); 4 runs RE298TPST_Fr1-4.raw, fractions 1-4; TMT10plex.
- Trypsin/P, 2 missed cleavages; Carbamidomethyl (C) fixed; Oxidation (M), Acetyl (Protein N-term), Deamidation (NQ), Phospho (STY) variable.
- Precursor 20 ppm first search, 4.5 ppm main search; FTMS fragment 20 ppm.
- PRIDE lists Q Exactive HF. The paper's phosphoproteome text says 9 fractions, while 4 are deposited.

No SDRF was built. Assigning channels to groups from reporter intensities would be an inference, not a stated map, and was not attempted.
