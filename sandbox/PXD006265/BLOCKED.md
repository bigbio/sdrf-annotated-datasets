Reason: no-channel-map (also contradicting-evidence)
Unblock: The authors supply a table of iTRAQ 4-plex channel (114-117), treatment (mock vs CA04) and donor/biological replicate for the soluble and insoluble runs, or Supplemental File 1 of the paper with channel headers.

PXD006265: NHBE (primary human bronchial epithelial cells) mock vs influenza A/California/04/2009 (CA04, MOI 1, 17 h), soluble and insoluble fractions, iTRAQ 4-plex, LTQ Orbitrap Velos Pro (raw header), HCD, MS-GF+ (PNNL DMS). 24 RAW files (Sol_01-12, Insol_01-12) are the 12 high-pH fractions of one plex per fraction type; no duplicate in the repository (PXD006263 is the label-free sister study).

What was checked (public sources):
- PRIDE project and file list: https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD006265 (/files)
- Paper PMC5599215 (Cell Rep 2017, PMID 28538182): Methods and legends; supplementary PDF https://ars.els-cdn.com/content/image/1-s2.0-S2211124717305338-mmc1.pdf, Figure S2A (drawing: C1, C2, V1, V2 tubes labeled 114-117, "two separate experiments"). mmc3 (Supplemental File 1) returned 404.
- MS-GF+ mzIdentML files (identical search settings in all 24: iTRAQ4plex N-term and K fixed, carbamidomethyl C fixed, Oxidation M variable, 20 ppm precursor, trypsin) and raw header (Orbitrap Velos Pro, HCD).

Why blocked: the channel-to-sample map exists only as a figure; it does not state which experiment or donor each channel is (donor count is inconsistent: one donor in the Fig 2 legend, two donors in Results, ages 3/10/17 in Methods), and a reporter-ion check on the deposited MGFs did not corroborate it (few PSMs, inconclusive). Biological replicate numbers cannot be established.
