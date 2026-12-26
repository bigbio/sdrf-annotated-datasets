# PXD020434: not ready for datasets/

The text below is the annotating agent's report.

# PXD020434 - BLOCKED

E. coli CheY / FliM hydroxyl-radical footprinting (XFMS), Agilent 6550 Q-TOF; Wheatley et al., Biophys J 2020 (PMC7499101). 11 MS2 runs. No SDRF built.

Why blocked (sample identity cannot be established):
- The run codes TC, TCF, TCFM, TCM and "FliMn" are not defined in anything read. The article page summary names four constructs (CheY, CheY D13K-Y106W, and the two CheY-FliMN fusions); assigning codes to them would be a guess. The deposited Mascot peptides only show native (TC, TCF) versus mutant (TCM, TCFM) residues.
- The run "FliMn-100-MS2" identifies native CheY peptides, so its name does not say what the specimen is.
- Three acquisition sessions (Dec 2017, search title "Expt1-Run2"; Jul 2018 "-r-001", some titled "Peptide3_Expt2"; Dec 2018 "Expt2"). No source read says whether these are independent irradiations/preparations or repeat analyses.

Sources: PRIDE record; acquisition metadata of all 11 .d archives; Fullmascotsearchreports.xlsx; Europe PMC full text (HTTP 500) and supplementaryFiles (server error); NCBI efetch (front matter only); PMC article page (read, methods summary); PMC supplement mmc1.pdf served only a "Preparing to download" interstitial (not worked around).

To unblock: Document S1 of the paper (supporting methods, Tables S1-S2) or the authors' run-to-construct and replicate key.
