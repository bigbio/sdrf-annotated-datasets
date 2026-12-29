# PXD005403 - BLOCKED

Reason: no-sample-map. No public source says which of the 90 RAW files holds which protein preparation (whole-cell or membrane), fractionation (SDS-PAGE or SCX), fraction or replicate.
Unblock: A run sheet from the submitters listing, for every RAW file, the preparation, fractionation method, fraction number and replicate, plus confirmation of the instrument(s) used.

## Detail
- Study: Brucella abortus 104M proteogenomics (PMID 28535754, PMC5442703). The paper states 90 samples (30 samples in triplicate) from whole-cell and membrane extracts, fractionated by SDS-PAGE or SCX.
- The deposit has 90 RAW files, 90 mgf and one mzid. File name series: 20141129/20141130/20150117_FB_*, 20150202/20150212/20150215_*CS_*, CS1-CS15 in pairs, FB-*-20150319, fb-8suo-*. None of these labels is defined in the record, paper or supplement.
- Raw headers: 50 runs are Q Exactive (46 min method, 96-well positions); 40 runs are LTQ (90 min method). The paper reports LTQ Orbitrap Velos with a 40 min gradient. The CS1-CS15 series is paired, not in triplicate.
- The mzid search pools the mgf files; the supplementary PSM table has no file column.

## Sources
- https://www.ebi.ac.uk/pride/archive/projects/PXD005403
- https://doi.org/10.1186/s12864-017-3800-9
