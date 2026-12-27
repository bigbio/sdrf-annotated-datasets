# PXD003080 - BLOCKED

**Project:** Liver proteins of Wistar Kyoto rats on standard or high-fat high-sucrose (HFHS) diets supplemented
with fish oil and/or grape polyphenols; 2D-DIGE part (part 2; the iTRAQ part is PXD003061).
MALDI-TOF/TOF, 4800 Proteomics Analyzer, trypsin.
**Publication:** https://doi.org/10.1016/j.jnutbio.2016.12.005 (PMID 28064013).

## What the deposit contains
- 18 `Spot_<n>.zip` archives of `.t2d` MS and MS/MS spectra, one per excised gel spot.
- 21 Mascot `.dat` files with `.mgf` peak lists and PRIDE XML. The PRIDE XML `ShortLabel` links each search to a
  spot (some spots were searched more than once), so the spot-to-file map is known.
- Every PRIDE XML gives the same sample: "Rattus with high-fat and sucrose diets", liver.
- The PRIDE protocol says only that pooled samples were labelled with Cy3 and Cy5 and separated by 2D gel.

## Why no SDRF is proposed
The study compares supplement groups (control, fish oil, grape polyphenols, both). Nothing that could be read
says which groups were pooled into the gel or gels each spot was cut from, how many gels or pools there were, or
whether all 18 spots come from the same material. One source for all spots, or one per spot, would both be
assumptions, and the compared variable could not be filled.

## Sources tried
- PRIDE records of PXD003080 and PXD003061, file list, PRIDE XML and Mascot result headers, spot archive listings.
- Europe PMC record of the publication (abstract only; not open access, no supplementary files listed). It lists a
  free copy at digital.csic.es (handle 10261/142935), which the session network policy does not allow.
- The group's open-access review (PMC5577612): names the diets and methods, not the gel or pool design.

## What would unblock it
The article's 2D-DIGE methods (the digital.csic.es copy): gel design (which diet and supplement pools, Cy dye
assignment) and which gel the identified spots were excised from.
