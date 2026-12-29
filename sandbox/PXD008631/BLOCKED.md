# PXD008631

Reason: no-channel-map. The two TMT10 runs cannot be assigned channel by channel to IgG or GREB1 pulldowns, vehicle or 17-AAG, or replicate.

Unblock: A per-run TMT10 channel table (antibody, treatment, replicate, unused channels) from the submitter.

## Checked

- PRIDE record and file list (2 raw files, 2 Mascot .dat files, no design file): https://www.ebi.ac.uk/pride/archive/projects/PXD008631
- Paper methods and Figure 4D legend: PMC5871718, https://doi.org/10.1016/j.cell.2018.02.030
- Supplements mmc1 to mmc6: https://pmc-oa-opendata.s3.amazonaws.com/PMC5871718.1/mmc1.xlsx (Table S1 GREB1 IP has replicate 1 and 2 ratios, no channel names)
- Mascot parameter blocks: https://ftp.pride.ebi.ac.uk/pride/data/archive/2018/05/PXD008631/F354476.dat and F354493.dat
- Mendeley Data 10.17632/8pzhg2tdyb.1: file listing read; the Figure 4 archive returned HTTP 403

## Known so far (for a later annotation)

- Homo sapiens, MCF-7 cell extract incubated with 10 uM 17-AAG or DMSO; immunoprecipitation with anti-GREB1 or rabbit IgG; SDS-PAGE and in-gel trypsin digestion.
- Search: Trypsin/P, 3 missed cleavages, precursor 10 ppm, fragment 0.02 Da; fixed Carbamidomethyl (C), TMT6plex (K); variable Acetyl (protein N-term), Oxidation (M), TMT6plex (N-term).
- Instrument: A01 raw header says Q Exactive HF; PRIDE says Q Exactive.
