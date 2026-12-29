# PXD022058 - blocked

Reason: no-channel-map. No public source read states which sample (cell line, compound or DMSO, dose, time, replicate) is in which TMT channel of the deposited multiplex.

Unblock: The submitters (corresponding laboratories of doi:10.1039/d0md00382d) supply the TMT channel-to-sample table for the run set esf_3130-esf_3153: reagent kit and channels used, cell line, treatment, dose, time and replicate per channel.

## Established
- 24 raw files (esf_3130.raw to esf_3153.raw) and one search export, wp-esf_145_f24_20191107.pep.xml, which lists all 24 files in one Proteome Discoverer 2.2.0.388 search. The submission is PARTIAL.
- Paper: Powell et al., RSC Med Chem 2021, PMID 34458741, PMC8372211, doi:10.1039/d0md00382d. PRIDE links no publication; the match rests on the compound names and submitting laboratory.
- The abstract names five cell lines for proteomics (MM1.S, Kelly, SK-N-DZ, HEK293T, MOLT-4). No source read says which one these 24 runs come from.
- PRIDE protocol: TMT 10- or 11-plex, DMSO in biological triplicate, compounds in singlicate to triplicate, 24 pooled high-pH fractions, SPS-MS3. It gives no channel assignment.
- Raw header of esf_3130.raw (first 4 MB): Orbitrap Fusion Lumos, Proxeon EASY-nLC, method esf_tmt_190min_10notch, sample field wp-esf_146 (the search export is named wp-esf_145; not explained). No compound or cell line name found in that range.
- Search export settings: trypsin (full), 2 missed cleavages, Sequest HT precursor 10 ppm and fragment 0.6 Da (PRIDE text says 20 ppm); static TMT6plex (K, peptide N-term) and carbamidomethyl (C); variable oxidation (M), deamidation (N, Q), phospho (S, T, Y), protein N-terminal acetyl, Met-loss, Met-loss+acetyl.

## Sources tried
- PRIDE record and file list; search export header and a pattern search of its text for sample names (none found).
- Europe PMC search, fullTextXML (not open access), supplementaryFiles (no archive returned), PDF render (HTTP 403).
- PMC efetch (front matter only); PMC article page (browser challenge); PMC BioC (no record).
- Publisher article page (HTTP 403); publisher supplement PDF URL (HTTP 404). The article states that the supplement holds chemical synthesis methods, compound characterization and Fig. S1-S3.
- One web search. No channel table found. The main text, figure legends and data availability statement of the paper were not read.

No partial SDRF was written: cell line, treatment and channel are unknown for every row.
