# PXD025862 - BLOCKED

Reason: the sample and replicate identity of the deposited runs is not established. No source names the five spectrum archives or their gel spots; R20180901163 reports none of the proteins the paper lists for the Ppr10-TAP purification, and nothing says whether the archives come from one purification or several.
Unblock: the submitter states, for each archive and spot, the strain (Ppr10-TAP or untagged), the purification (biological replicate) and the gel band. A curator should also read the supplement (Tables S1 and S2), which may already answer this.

## Checked
- PRIDE record and file list: 5 archives of MALDI-TOF/TOF spectra (.t2d), 7 Mascot result exports (.xlt).
- Full text (PMC8258696, JBC 2021, doi 10.1016/j.jbc.2021.100869): Figure 4A, bands present only in the Ppr10-TAP lane were excised and identified; no run names.
- All 7 result exports and the listing of all 5 archives. Spots: R20171200024 D16-D17; R20171200155 I19-I21; R20180300267 H14-H18; R20180400380 A8-A11; R20180901163 P11-P12.
- Four archives report proteins the paper lists (aconitase/Mrpl49, malic enzyme, Rsm28, Anc1, Mrp4, Mrps9, SPBP4H10.18c, Nam9, Mrpl7, Yml6). This agrees with the paper but is an inference from the data, not a stated mapping. R20180901163 reports none.
- Suffixes F, S, U_S and N on the exports go with different search databases (SwissProt, S. pombe sets); they are not sample labels.
- Supplement: not retrieved (HTTP 500 / browser check / 403).

## Notes for a later annotation
- Organism Schizosaccharomyces pombe; instrument 5800 TOF/TOF; trypsin; carbamidomethyl (C) fixed, oxidation (M) variable.
- The record's data-processing text names an Arabidopsis IPI database, which does not match the result exports; its tolerances (20 ppm, 0.1 Da) need checking before use.
