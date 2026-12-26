# PXD040940: blocked, no TMT channel-to-sample map

LBP and hepatic lipid droplets. Publication: https://doi.org/10.1038/s41467-024-47553-5 (PMC11016120).
No SDRF was built: 17 of the 24 deposited raw files cannot be assigned to samples.

## What the deposit holds

- 17 TMT6plex runs in three sets: `DD066TQ01_1..6`, `DD066TQ02_1..6` and `DD066TQ03_1,2,3,5,6`
  (`DD066TQ03_4` is not deposited), Orbitrap Exploris 480.
- 7 label-free lipid-droplet runs: `RE275LQ_Fed1..3_LD`, `RE275LQ_FAST3..4_LD`, `RE414LQ_FAST1..2_LD`,
  Orbitrap Exploris 480, FAIMS CV -45 and -65.

## What blocks it

The Proteome Discoverer results `DD066TQ01_.msf`, `DD066TQ02_.msf` and `DD066TQ03_.msf` name the samples only by
channel (`DD066TQ01_ - [126]` to `[131]`, channel 126 marked `Control`). The article does not describe a TMT
experiment in its proteomics methods, and no source read says which genotype, diet or replicate is in which
channel, or what distinguishes the three sets. No channel was assigned from reporter intensities.

## The label-free part could be annotated

`RE275LQ_FAST3_LD.msf` lists the seven lipid-droplet runs as seven separate samples, named like the files (Fed or
FAST), matching the article's comparison of liver lipid droplets before and after a 24 h fast. Two points to settle:

- four fasted runs are deposited, while the article states three biological replicates per group;
- the acquisition names inside two raw files differ from the deposited names (`RE275LQ_FAST3_LD` was acquired as
  `RE274LQ_FAST2_LD`, `RE275LQ_FAST4_LD` as `RE274LQ_FAST3_LD`).

## Other disagreements to carry into an annotation

- The PRIDE record says Homo sapiens. The article (C57BL/6J mouse liver) and the searches (mouse FASTA) say mouse.
- The PRIDE record also lists a Q Exactive HF. All 24 raw headers name the Orbitrap Exploris 480.

## What was read

PRIDE record and file list; article full text; the supplementary file description, reporting summary and supplement
PDFs (searched for TMT and proteomics terms); Supplementary Data 1 and Source Data; the first 3 MB of each of the 24
raw files; the study definition and workflow tables of the four `.msf` results named above.

## What would unblock it

A channel table for the three TMT sets (genotype, diet, fasting state, animal or replicate for channels 126 to 131),
from the authors, and confirmation of which three fasted runs the article used.
