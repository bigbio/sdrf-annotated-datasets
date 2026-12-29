# PXD008406: BLOCKED (incomplete annotation)

Reason:
1. The 22 fraction files are TMT10plex runs, but only 8 channels are assigned by any public source
   (WT_1-4 = TMT127N, TMT127C, TMT128N, TMT128C; KO_1-4 = TMT129C, TMT130N, TMT130C, TMT131).
   TMT126 and TMT129N carry reporter signal of similar size, so they are not empty, and their
   samples are not named. 44 file-channel rows are missing from PXD008406.sdrf.tsv.
2. 100wk-TMT-9-std.raw and 100wk-TMT-9-CE37.raw are not annotated. They were acquired on 2016-04-29,
   are not in the deposited MaxQuant search and differ in gradient or collision energy. No source says
   which sample or labelled set they contain.

Sources checked: PRIDE record and file list, full text (PMC5775731), supplementary Table S1,
MaxQuantOutput.tar.gz (parameters, summary, protein groups, evidence), raw file headers.
The article's Data Availability route is the PRIDE accession only; no code or data repository was found
in the text read.

Unblock:
- Ask the submitters what was in TMT126 and TMT129N (or a written statement that these channels are to be
  treated as unused or excluded, with what they held).
- Ask them which sample the two 100wk-TMT-9 files contain and whether they are method-comparison
  injections of fraction 9 of the same labelled pool.
- Ask them to confirm the channel order derived from the MaxQuant output.

The SDRF in this folder is a partial draft (8 of 10 channels, 22 of 24 raw files). The empty channel rows in
the build input (not committed) exist only so the build tool could run; they do not mean the channels are unused.
