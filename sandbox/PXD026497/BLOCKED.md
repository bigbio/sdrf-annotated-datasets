# PXD026497 - BLOCKED (no SDRF)

Drosophila melanogaster embryo nuclear extract, immunoprecipitation with anti-Su(Hw) (PMC8263732, PMID 34234130, doi 10.1038/s41467-021-24407-y). 15 raw files, `ea_ELei_SU_pH6v1_1to15__01` to `__15`.

## Why blocked

Each run is a light/heavy dimethyl duplex, but no source says what the light and the heavy sample are (`no-channel-map`). Neither the paper nor the PRIDE record mentions the labelling.

- Supplementary Table 1 gives "Ratio H/L Su(Hw)" per protein: Su(Hw) 212, pita 166, CP190 92.
- In the deposited mzTab, peptides that can be labelled have a mass shift of about +32.05 or +28.03 per free N-terminus and lysine; none is unlabelled. The search was split into the label states `sil0` and `sil1`.
- The high ratio of the bait suggests that heavy is the Su(Hw) immunoprecipitate and light a control. Normal guinea pig serum is the control of the western blots, but no source says that it was used here.

## What is known

- The immunoprecipitate comes from embryos aged 0-24 h (Oregon-R); six replicates were pooled.
- Raw headers: Orbitrap Fusion Lumos (PRIDE says LTQ Orbitrap Velos), DDA, HCD 33, MS2 in the ion trap, MS1 375-1500 m/z.
- MaxQuant 1.6.6.0; carbamidomethyl C fixed, oxidation M and protein N-terminal acetylation variable.
- The heavy shift (+32.0506 in the calculated masses) is not Dimethyl:2H(4) (UNIMOD:199, +32.0564); it fits a dimethyl label with two 13C and two 2H.

## What would unblock it

The authors or the NIDDK Mass Spectrometry Facility state the light and the heavy sample, or deposit the MaxQuant parameter file with the experiment design.

## Note

The sister record PXD026493 (CP190) is in `datasets/` as label free with an LTQ Orbitrap Velos. Supplementary Table 2 of the same paper gives H/L ratios for CP190, so its label and instrument should be checked.

## Sources read

PRIDE record and file list, full text, supplementary PDF and source data, peer review file, mzTab, headers of all 15 raw files.
