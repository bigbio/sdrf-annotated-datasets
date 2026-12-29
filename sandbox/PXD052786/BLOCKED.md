# PXD052786: BLOCKED (no channel map)

Genome dilution by cell growth, Lanz et al., Nat Struct Mol Biol 2024. 137 raw files: yeast triple SILAC, yeast TMT10plex and TMTpro 16plex, mouse hepatocyte TMT.

**Reason.** The paper gives the SILAC and TMT channel of every sample only in Supplementary Table 12, and says the labels were swapped between replicates. That table could not be read: PMC shows a CAPTCHA, the publisher's page was unavailable, bioRxiv answered HTTP 429, Europe PMC has no supplement.

**To unblock (a curator can do this in a browser).** Download Supplementary Table 12 (`NIHMS2150604-supplement-Table_S12.xlsx`) from https://pmc.ncbi.nlm.nih.gov/articles/PMC13015536/. The analysis code linked in the paper (github.com/mikechucklanz/Yeast-proteomics-processing-and-slope-calculation) was not read and may help.

## Known for a later annotation
Raw files per deposited search table (sampled, names without the trailing instrument number):

| Table | Raw files | Content by name |
|---|---|---|
| msms_G1arrest_glucose.txt | Yeast_Size_Rep_1-3 (8 fractions each), FL2001379, 381, 383 | SILAC |
| msms_G1arrest_SCEG.txt | G1arrest-SCEG_1-3, FL2003265-267 | SILAC |
| msms_SCEG.txt | FL2001985 to FL2002008 (15 files) | SILAC |
| msms_sizemuts.txt | FL2002012 to FL2002035 (24 files, 12 of them run twice) | SILAC |
| msms_dip_hap_whi5.txt | FL0032809 to FL0032819 (8 files) | SILAC |
| msms_liver.txt | FL2001788 to FL2001800 (8 files) | mouse hepatocytes, TMT |
| msms_msn24.txt | FL2001785, FL2002617 to FL2002631 (9 files) | TMT |
| msms_rapa.txt | FL2003194 to FL2003219 (18 files) | TMT |
| msms_16plex.txt | FL2003010 to FL2003053 (9 files) | TMTpro 16plex |

Not seen in the sampled parts: FL0032179_20220111115005, FL2001981, FL2001983, FL2002010, Yeast_Size_Rep_1_Fraction_1-002, Yeast_Size_Rep_3_Fraction_8-004.

- All raw files: Orbitrap Fusion Lumos. SILAC runs (92): MS2 by HCD at 31 in the ion trap, MS1 375-1500 m/z, 140 min. TMT runs (45): MS2 by CID at 35 in the ion trap, SPS-MS3 by HCD at 65 in the Orbitrap, MS1 380-1400 m/z, 180 min. The paper states CID 34 for TMT.
- Search (paper): MaxQuant 2.4.2; Carbamidomethyl C fixed; Oxidation M and Acetyl protein N-term variable; SILAC Arg6/Lys4 and Arg10/Lys8. Trypsin.
- The phosphopeptide runs on the timsTOF SCP are not in this record.
