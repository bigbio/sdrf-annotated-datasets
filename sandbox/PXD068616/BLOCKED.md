# PXD068616: BLOCKED

Reason: no-sample-map. No source states what zhurui-mc-1, -2, -3 and zhurui-mc-pi-4k contain (protein, substrate or variant, control, gel band, replicate).

Unblock: the submitter gives the sample for each of the four raw files, says whether mc-1 to mc-3 are independent replicates, and confirms the instrument and search settings. The Supplementary Information PDF (Supplementary Tables 1 and 2) should also be read; it could not be downloaded here.

## Checked
- PRIDE record and file list: two files, zhurui.zip and LIC.txt. No design file or sample sheet.
- Outer zip listing: four inner zips. The first entry of each is the raw file of the same name (later entries not listed).
- Leading part of each raw file: paths zhurui-mc-*.raw, method Neo-DDA-90min-400nl, Orbitrap Fusion Lumos. No sample identity seen in the strings filtered for.
- LIC.txt: Mascot result for zhurui-mc-1 only.
- Paper (Europe PMC full text): in vitro OsPI4Kgamma7 kinase assay, gel excision, tryptic LC-MS/MS; no run names.
- Supplements obtained: peer review file, file descriptions, Supplementary Data 1, 2, 5, 6, 7 and part of the Source Data. No run-to-sample map found.

## Disagreements between sources
- Instrument: raw headers Orbitrap Fusion Lumos; PRIDE Q Exactive HF; paper Q-Exactive.
- Search: paper describes iTRAQ and methylthio; LIC.txt has no iTRAQ, Carbamidomethyl fixed, 10 ppm; PRIDE protocol 20 ppm.
