# PXD058284 - BLOCKED (no folder-to-isolate map; single archive)

Intact-protein MALDI-TOF MS (Bruker Microflex) subtyping of carbapenemases in 581 Gram-negative clinical isolates (469 carbapenemase-producing, 112 negative), ten bacterial species, Seegene Medical Foundation. The deposit is one archive, CPE.zip (705 spectra), and one result table, Result.xlsx.

Reason: The folders in CPE.zip carry isolate numbers (up to 727) that differ from the isolate IDs of the deposited result table (1-469 and 1-112). Nothing read links them, so the species of a spectrum, and with it the required organism value per sample, cannot be established. In addition, all spectra sit in one archive, and `sdrf-tools build` refuses a data file claimed by more than one sample. The corpus does hold SDRFs with many rows on one archive, so this second point is a limit of the build step; the missing map would block the dataset on its own.

Unblock: A submitter table giving, for each isolate folder in CPE.zip, the species and the matching Table S2 isolate ID; preferably one archive per isolate and preparation.

Checked: PRIDE record and file list; full text (Europe PMC, PMC11784181); Result.xlsx (both sheets); CPE.zip member list, Bruker acquisition parameter files (no species or isolate name usable as a map). Not read: the supplemental DOCX (Europe PMC supplementary files returned server errors, the publisher refused the download, the PMC page showed a bot check).

https://www.ebi.ac.uk/pride/archive/projects/PXD058284
