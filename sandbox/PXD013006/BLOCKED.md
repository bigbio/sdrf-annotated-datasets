# PXD013006: blocked (no-channel-map, no-sample-map)

Two experiments on IL-13 and mouse type 2 pneumocyte organoids: a label-free cell proteome (Fusion Lumos, 12 samples and 4 pools) and a TMT 11-plex secretome (Q Exactive HF-X, 22 of 24 fractions deposited).

- TMT: paper and record list nine channels: 127N, 127C, 128N control rep 1-3; 129N, 129C, 130N IL-13 rep 1-3; 130C, 131N, 131C medium-only rep 1-3. TMT126 and TMT128C are not mentioned, yet they carry the same reporter signal as the others (checked in 1296 MS2 spectra of F18). Two samples are therefore undocumented.
- Label-free: nothing links the sample IDs in the file names to treatment, fibroblast genotype (wild type or Stat6-/-) or replicate. In 7 of 12 files the acquisition name in the raw header is a different ID than the deposited name.
- Fractions F3 and F6 are not deposited; F1.raw carries F11 in its acquisition name.

Unblock: the content of TMT126 and TMT128C, and a sample table for the label-free runs, from the submitters.
