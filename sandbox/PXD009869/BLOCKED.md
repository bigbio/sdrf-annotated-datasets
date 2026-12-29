# PXD009869: BLOCKED (run-to-fraction and replicate map missing)

Reason: the 9 RAR archives hold 223 Thermo RAW files (one named blank.RAW); no source read says which gel fraction, injection, preparation or biological sample each file is, and the stage of posteriorsilkgland_1.raw.rar is not stated.
Unblock: the submitters give a table with one line per RAW file: developmental stage, biological sample, gel slice (fraction), replicate injection, and the role of blank.RAW and of repeated or re-acquired runs.

## What is established
- Bombyx mori, posterior silk gland, LTQ Orbitrap, trypsin, SDS-PAGE with in-gel digestion (PRIDE record).
- Archive names give a stage for 8 of 9 archives: day 1, 3 (three archives), 5 (two archives) and 7 of the fifth instar larva, and ripe silkworm.

RAW files per archive (member names read from the RAR headers):

| Archive | RAW files | Header dates |
|---|---|---|
| thefirstdayof5thinstarlarva | 36 | 2010-03-18 |
| thethirddayof5thinstarlarva | 36 | 2009-08-04 |
| thethirddayof5thinstarlarva_2 | 15 | 2007-12 |
| thethirddayof5thinstarlarva_3 | 13 | 2007-06 |
| thefifthdayof5thinstarlarva | 40 | 2009-09 |
| thefifthdayof5thinstarlarva_2 | 21 | 2007-07 |
| theseventhdayof5thinstarlarva | 41 | 2009-11 |
| ripesilkworm | 7 | 2007-11-22 |
| posteriorsilkgland_1 | 14 | 2007-05 |

The number patterns in many names (for example zhong_1_1 to zhong_12_3) look like fraction and injection indices, but nothing states this, and the older archives contain reruns and other naming schemes that do not follow it.

## What was checked
- PRIDE record and file list: https://www.ebi.ac.uk/pride/archive/projects/PXD009869 (no sample or run table).
- Headers of all 9 archives, by HTTP range requests; the RAW data were not downloaded.
- Start of ZB1.dat (Mascot header only): 20 ppm precursor and 0.1 Da fragment tolerance, fixed carbamidomethyl (C), variable pyro-Glu (N-term Q), oxidation (M), deamidation (NQ). The PRIDE record states 0.6 Da and also lists protein N-terminal acetylation. A later annotation has to settle this.
- Reanalysis paper PMID 31250652 (https://doi.org/10.1021/acs.jproteome.8b00965): abstract and figshare supplement (table openings screened); no run map found. Main text not open access.
- Li et al. 2011, PMID 21657221 (https://doi.org/10.1021/pr200196x), label-free shotgun study of this tissue at day 3, day 5 and wandering stage from the same laboratory: abstract and figshare supplement; no run map. Main text not read (publisher returned HTTP 403). Whether it is the source of these RAW files is not established.
