# PXD008664 - BLOCKED (LysC file failed independent review)

Purified filamentous hemagglutinin of Bordetella pertussis and B. bronchiseptica, 16O/18O labelling, Bruker solariX, 10 .baf files, drafted as three SDRFs split by protease (AspN, Lys-C, trypsin).

Reason: the Lys-C SDRF failed two independent reviews. The deposited no-enzyme search result of `DJ_FHA_BB_16O_LysC.baf` looks tryptic (about half of the confident peptides end in Arg and most recur in the trypsin run), while the file name and acquisition folder say Lys-C. The first repair kept Lys-C with a recorded conflict; the second review did not accept that. The AspN and trypsin SDRFs passed review and are kept here so the dataset stays together.

Unblock: the submitter confirms which protease was used for `DJ_FHA_BB_16O_LysC.baf`, or a curator decides the value from the spectra; then repair the Lys-C SDRF, review it, and promote all three files.

Checked: PRIDE record and file list, the FEBS Open Bio paper (PMC6070651), per-run mzIdentML and MGF headers.

https://www.ebi.ac.uk/pride/archive/projects/PXD008664
