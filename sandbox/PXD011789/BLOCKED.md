# PXD011789: Mitoprotein-induced stress time course in Saccharomyces cerevisiae (TMT10plex)

Reason: no public source read assigns the TMT10plex channels to the ten samples (5 time points x clogger/control) or the three raw-file sets (black, blue, green) to biological replicates.
Unblock: the submitters supply a channel-to-sample table per set, or one is found in the article (DOI 10.1038/s41556-019-0294-5) or its supplementary files once they can be read.

## What was checked

- PRIDE project record and file list: 36 raw files (sets black, blue, green, each fractions F1-F12) and Mascot .dat results; no sample sheet or design file. The protocol states three biological replicates, each with 10 samples (0, 90, 270, 540 min and 18 h; b2-DHFR clogger and cytosolic DHFR control), labelled with TMT10plex. It gives no channel assignment.
- Mascot result F073739.dat (header): search settings and a peak-list path under a folder "black"; no sample names in the part read. No other .dat header was read.
- Raw header of the blue F1 file (first 300 kB): instrument Q Exactive Plus and a 60 min TMT10 method; no channel or sample annotation found. The black and green headers could not be downloaded (connection reset).
- Europe PMC: abstract only, no PMC full text. OpenAlex reports the article closed access.
- Article page and supplementary files (nature.com, link.springer.com, static-content.springer.com): HTTP 503 on repeated attempts. A Wayback Machine copy of the supplement is listed, but the download was reset. The supplement has therefore NOT been read and may hold the map.
- GEO GSE116749 (series record): RNA-seq only, different time points and design; it says nothing about TMT channels.

## For a later run

Search settings (from the F073739.dat header and the PRIDE protocols): Trypsin/P, up to 2 missed cleavages, 10 ppm / 0.02 Da; fixed Carbamidomethyl (C) and TMT10plex (K); variable Acetyl (Protein N-term), Oxidation (M) and TMT10plex (N-term). The PRIDE instrument field says Q Exactive; the protocol and the raw header say Q Exactive Plus. Fraction numbers follow the F1-F12 file suffixes. The set colours must not be assigned to replicates or channels without a statement from a source.
