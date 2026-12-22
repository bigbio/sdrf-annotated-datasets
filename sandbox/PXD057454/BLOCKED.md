# PXD057454 — blocked (NordicSDRF israel-smallest-20)

**Status:** blocked; no SDRF approved.

Tracker status: evidence review: isotope channel map pending

## Evidence note

# PXD057454: isotope channel key pending

The [PRIDE file list](https://www.ebi.ac.uk/pride/archive/projects/PXD057454) contains four RAW files, `Seq84734_88min_480Ex1.raw` through `Seq84737_88min_480Ex1.raw`, each with a matching mzML. The deposited [File_Description](https://ftp.pride.ebi.ac.uk/pride/data/archive/2025/10/PXD057454/File_Description) maps the mzML stems in order to `Day1_1`, `Day1_2`, `Day2_1`, and `Day2_2`. The PRIDE protocol states that comparative samples were labeled with heavy and light formaldehyde and combined before analysis. The compared condition is cyanophage NblA overexpression versus no overexpression in *Synechococcus* WH8109.

The deposited key resolves the four run labels, but neither it nor the PRIDE project record assigns heavy versus light label to the two conditions. An SDRF for the mixed runs requires that channel mapping; do not infer it from day or sequence order.
