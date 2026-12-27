# PXD013020: not ready for datasets/

Every deposited archive breaks off partway: the data are incomplete.

## Latest review of PXD013020 (FAIL)
Six biological samples and their group assignment are supported, but each row stands for one .rar that holds four or five separate fraction runs, with fraction identifier 1; the deposited archives also lack fraction data.

- **important** (rows 1-6: assay name, comment[data file], comment[fraction identifier]): Each row represents an archive containing 4 or 5 separate 2D-LC fraction runs, yet declares fraction identifier 1 beside a two-dimensional fractionation method. Correction: one row per sample and fraction run actually present, with the fraction number from the _F00n folder name and a data-file convention a maintainer accepts for members of a .rar; otherwise do not publish under datasets/.
- **important** (dataset completeness (all rows)): The deposit is missing data: in every archive the header chain breaks inside the last fraction folder (zero bytes where the next header should be, no RAR5 end-of-archive record), and five archives have no folder for one of the five fractions. Correction: ask the submitter or PRIDE for intact archives, or keep the annotation in sandbox/ as incomplete and name the affected sample and fraction.

