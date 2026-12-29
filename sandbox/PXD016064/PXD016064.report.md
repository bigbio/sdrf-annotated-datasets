# PXD016064 - BLOCKED (no TMT channel map for the 2D-TPP sets)

PXD016064, "Thermal proteome profiling in Clostridium saccharolyticum" (Kluenemann et al., Nature 2021, doi:10.1038/s41586-021-03891-8): TMT10plex, Q Exactive family, 36 raw files and 36 Mascot result files. 30 raw files are 2D-TPP lysate sets (five temperature pairs, 6 fractions each) and 6 are a 48 h duloxetine expression set (6 fractions).

Reason: No source read assigns the TMT channels of the five 2D-TPP sets to temperature and duloxetine concentration. The authors' TPP table holds values by temperature and concentration only. The one Mascot peak list checked holds no reporter ions. The paper's supplement was not served (PMC bot check, Springer Nature HTTP 503, Europe PMC not open access), so it has not been checked.

Unblock: The channel layout of the five TPP sets, from the submitter or from the supplement. For the 48 h set, the authors' code (exp11protconcentration.R) already gives 126/127L/127H/128L/128H = 0/0.5/2/10/50 uM (replicate 1) and 129L/129H/130L/130H/131L = the same (replicate 2). Still open for it: whether the replicates are biological.

Checked: PRIDE record and file list; article text on PMC; the 2018 bacterial TPP method paper (no channel layout found); the code repository github.com/sandrejev/drugs_bioaccumulation (tree and history file names); headers of 33 Mascot files and part of one peak list; the sister deposit PXD016062 file list (only raw and search files). Raw files were not downloaded (about 0.6-0.8 GB each).

Also to note for a later annotation: the paper states a Q Exactive Plus for some other experiments, PRIDE lists "Q Exactive"; confirm the instrument from a raw header. Filenames contain "Ecoli_Csacch", while the Mascot database read in the headers is C. saccharolyticum only.

https://www.ebi.ac.uk/pride/archive/projects/PXD016064
