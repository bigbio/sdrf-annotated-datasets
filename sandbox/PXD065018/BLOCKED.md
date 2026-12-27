# PXD065018: blocked, no SDRF built

"Pharmacoproteomic profiling identifies secreted markers for aberrant drug action" (Cellzome).
Secretome of a hepatocyte model exposed to drugs and tool compounds with different levels of
concern for drug-induced liver injury, TMTpro 18-plex.
Preprint: DOI 10.1101/2024.10.16.618637 (bioRxiv, CC BY-NC-ND).

## What is established
- 64 RAR-packed raw files: 8 plate ids (P0430839B to P0430965B), 8 fractions each.
- `mapping_raw2dat_expt.txt` links experiment id, plate id, fraction, raw file and Mascot result.
- One Mascot result read (`F675871.dat`): database sprot2024_human, Trypsin/P, 10 ppm and
  0.02 Da, Carbamidomethyl (C) and TMTpro (K) fixed; Acetyl (protein N-term), Oxidation (M) and
  TMTpro (N-term) variable.

## What is missing
No source read here says which compound, concentration, time point or control is in each TMT
channel of each plate, so neither the sample rows nor the study factor can be written.

## What was tried
- PRIDE project record and full file list: no design or sample sheet; no publication is listed.
- `mapping_raw2dat_expt.txt`: runs only, no channels.
- Header of `F675871.dat`: no sample names, and the QUANTITATION field is empty.
- Preprint full text and supplements: www.biorxiv.org and api.biorxiv.org are refused by this
  session's network policy; Europe PMC holds the abstract only (PPR927238, full-text call HTTP 500).

## What would unblock it
A plate and channel to treatment table (compound, dose, exposure time, vehicle controls) and the
identity of the hepatocyte model, from the preprint's supplement or from the authors. Note also
that the raw files are deposited as `.raw.rar` archives.
